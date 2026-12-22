
# Independent Brute-Force Oracle
# Validates Baseline and Optimized Parking Algorithms

from parking_baseline import ParkingLotBaseline
from parking_optimized import ParkingLotOptimized


# Vehicle compatibility rules
COMPATIBILITY = {
    "Motorcycle": ["Small", "Medium", "Large"],
    "Car": ["Medium", "Large"],
    "Truck": ["Large"]
}


class ParkingOracle:

    def __init__(self):

        # Independent representation of parking spaces
        self.spaces = [
            {"id": "S1", "size": "Small", "vehicle": None},
            {"id": "S2", "size": "Medium", "vehicle": None},
            {"id": "S3", "size": "Large", "vehicle": None},
            {"id": "S4", "size": "Small", "vehicle": None},
            {"id": "S5", "size": "Medium", "vehicle": None},
            {"id": "S6", "size": "Large", "vehicle": None}
        ]

        # Independently track vehicle types
        self.vehicle_sizes = {}

    def allocate(self, vehicle_id, vehicle_size):

        # Validate vehicle ID
        if not isinstance(vehicle_id, str) or not vehicle_id.strip():
            return None

        vehicle_id = vehicle_id.strip()

        # Validate vehicle size
        if vehicle_size not in COMPATIBILITY:
            return None

        # Reject duplicate vehicle IDs
        if vehicle_id in self.vehicle_sizes:
            return None

        # Independent linear search for the first compatible space
        for space in self.spaces:

            if (
                space["vehicle"] is None
                and space["size"] in COMPATIBILITY[vehicle_size]
            ):

                space["vehicle"] = vehicle_id
                self.vehicle_sizes[vehicle_id] = vehicle_size

                return space["id"]

        return None

    def depart(self, vehicle_id):

        if not isinstance(vehicle_id, str) or not vehicle_id.strip():
            return False

        vehicle_id = vehicle_id.strip()

        for space in self.spaces:

            if space["vehicle"] == vehicle_id:

                space["vehicle"] = None
                self.vehicle_sizes.pop(vehicle_id, None)

                return True

        return False


# --------------------------------------------------
# BASELINE INVARIANT VALIDATION
# --------------------------------------------------

def validate_baseline_invariants(parking, oracle):

    occupied = {}

    for space in parking.spaces:

        vehicle_id = space["vehicle_id"]

        if vehicle_id is not None:

            # Invariant 1: No vehicle occupies multiple spaces
            assert vehicle_id not in occupied, \
                "Duplicate vehicle assignment"

            occupied[vehicle_id] = space["id"]

            # Invariant 2: Vehicle-space compatibility
            vehicle_size = oracle.vehicle_sizes[vehicle_id]

            assert space["size"] in COMPATIBILITY[vehicle_size], \
                "Incompatible vehicle-space assignment"

    # Invariant 3: Every occupied space matches the oracle
    expected = {
        space["vehicle"]: space["id"]
        for space in oracle.spaces
        if space["vehicle"] is not None
    }

    assert occupied == expected, \
        "Baseline assignments do not match oracle"

    return True


# --------------------------------------------------
# OPTIMIZED INVARIANT VALIDATION
# --------------------------------------------------

def validate_optimized_invariants(parking, oracle):

    occupied = {}

    for space_id, space in parking.spaces.items():

        vehicle_id = space["vehicle_id"]

        if vehicle_id is not None:

            # Invariant 1: No vehicle occupies multiple spaces
            assert vehicle_id not in occupied, \
                "Duplicate vehicle assignment"

            occupied[vehicle_id] = space_id

            # Invariant 2: Vehicle-space compatibility
            vehicle_size = oracle.vehicle_sizes[vehicle_id]

            assert space["size"] in COMPATIBILITY[vehicle_size], \
                "Incompatible vehicle-space assignment"

    # Invariant 3: Vehicle map must match occupied spaces
    assert occupied == parking.vehicle_map, \
        "Vehicle map does not match occupied spaces"

    # Compare optimized assignments with independent oracle
    expected = {
        space["vehicle"]: space["id"]
        for space in oracle.spaces
        if space["vehicle"] is not None
    }

    assert occupied == expected, \
        "Optimized assignments do not match oracle"

    # Invariant 4: Every free space must occur exactly once
    # in its correct available heap

    heap_counts = {}

    for size, heap in parking.available_heaps.items():

        assert len(heap) == len(set(heap)), \
            "Duplicate space in heap"

        for number, space_id in heap:

            assert parking.spaces[space_id]["size"] == size, \
                "Space stored in incorrect heap"

            assert parking.spaces[space_id]["vehicle_id"] is None, \
                "Occupied space found in available heap"

            heap_counts[space_id] = heap_counts.get(space_id, 0) + 1

    for space_id, space in parking.spaces.items():

        if space["vehicle_id"] is None:

            assert heap_counts.get(space_id, 0) == 1, \
                "Free space missing or duplicated in heap"

        else:

            assert heap_counts.get(space_id, 0) == 0, \
                "Occupied space found in heap"

    return True


# --------------------------------------------------
# MAIN VALIDATION
# --------------------------------------------------

def main():

    baseline = ParkingLotBaseline()
    optimized = ParkingLotOptimized()
    oracle = ParkingOracle()

    arrivals = [
        ("V101", "Car"),
        ("V102", "Motorcycle"),
        ("V103", "Truck"),
        ("V104", "Car"),
        ("V105", "Motorcycle"),
        ("V106", "Truck"),
        ("V107", "Car")
    ]

    print("INDEPENDENT ORACLE VALIDATION")
    print("-" * 65)

    # Test arrivals
    for vehicle_id, size in arrivals:

        # Oracle expected result
        expected = oracle.allocate(vehicle_id, size)

        # Baseline result
        baseline_result = baseline.allocate(
            vehicle_id, size, "10:00", "12:00"
        )

        actual_baseline = baseline_result.get("space_id")

        # Optimized result
        optimized_result = optimized.allocate(
            vehicle_id, size, "10:00", "12:00"
        )

        actual_optimized = optimized_result.get("space_id")

        # Compare all three results
        assert expected == actual_baseline, \
            "Baseline does not match independent oracle"

        assert expected == actual_optimized, \
            "Optimized algorithm does not match independent oracle"

        # Check invariants after every arrival
        validate_baseline_invariants(baseline, oracle)
        validate_optimized_invariants(optimized, oracle)

        print(
            vehicle_id,
            "| Oracle:", expected,
            "| Baseline:", actual_baseline,
            "| Optimized:", actual_optimized,
            "| PASS"
        )

    # ----------------------------------------------
    # Test departure
    # ----------------------------------------------

    print("\nTESTING DEPARTURE")

    expected_departure = oracle.depart("V102")

    baseline_departure = baseline.depart("V102")
    optimized_departure = optimized.depart("V102")

    assert expected_departure
    assert baseline_departure["success"]
    assert optimized_departure["success"]

    validate_baseline_invariants(baseline, oracle)
    validate_optimized_invariants(optimized, oracle)

    print("V102 departure: PASS")

    # ----------------------------------------------
    # Test released-space reuse
    # ----------------------------------------------

    print("\nTESTING RELEASED SPACE REUSE")

    expected = oracle.allocate("V108", "Motorcycle")

    baseline_result = baseline.allocate(
        "V108", "Motorcycle", "11:00", "13:00"
    )

    optimized_result = optimized.allocate(
        "V108", "Motorcycle", "11:00", "13:00"
    )

    assert expected == baseline_result.get("space_id")
    assert expected == optimized_result.get("space_id")

    validate_baseline_invariants(baseline, oracle)
    validate_optimized_invariants(optimized, oracle)

    print("Oracle:", expected)
    print("Baseline:", baseline_result.get("space_id"))
    print("Optimized:", optimized_result.get("space_id"))
    print("Released space reuse: PASS")

    # ----------------------------------------------
    # Final result
    # ----------------------------------------------

    print("\n" + "=" * 65)
    print("ALL ORACLE VALIDATIONS PASSED!")
    print("Baseline and Optimized implementations are consistent.")
    print("All checked parking invariants are satisfied.")
    print("=" * 65)


if __name__ == "__main__":
    main()
