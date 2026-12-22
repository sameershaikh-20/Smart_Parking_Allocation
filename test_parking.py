
# Testing both parking allocation algorithms

import unittest

from parking_baseline import ParkingLotBaseline
from parking_optimized import ParkingLotOptimized


class ParkingTests(unittest.TestCase):

    def setUp(self):
        # Create fresh parking facilities for every test
        self.baseline = ParkingLotBaseline()
        self.optimized = ParkingLotOptimized()
        self.parking_lots = [self.baseline, self.optimized]

    def test_normal_allocation(self):
        for parking in self.parking_lots:
            result = parking.allocate(
                "V101", "Car", "10:00", "12:00"
            )

            self.assertTrue(result["success"])
            self.assertEqual(result["space_id"], "S2")

    def test_full_parking(self):
        vehicles = [
            ("V101", "Car"),
            ("V102", "Motorcycle"),
            ("V103", "Truck"),
            ("V104", "Car"),
            ("V105", "Motorcycle"),
            ("V106", "Truck")
        ]

        for parking in self.parking_lots:
            for vehicle_id, size in vehicles:
                parking.allocate(
                    vehicle_id, size, "10:00", "12:00"
                )

            result = parking.allocate(
                "V107", "Car", "10:30", "13:00"
            )

            self.assertFalse(result["success"])

    def test_vehicle_compatibility(self):
        for parking in self.parking_lots:
            result = parking.allocate(
                "V101", "Truck", "10:00", "12:00"
            )

            self.assertTrue(result["success"])
            self.assertEqual(result["space_id"], "S3")

    def test_truck_rejected_when_large_spaces_full(self):
        for parking in self.parking_lots:
            parking.allocate("V101", "Truck", "10:00", "12:00")
            parking.allocate("V102", "Truck", "10:00", "12:00")

            result = parking.allocate(
                "V103", "Truck", "10:30", "13:00"
            )

            # Small and Medium spaces are not compatible with Trucks
            self.assertFalse(result["success"])

    
    
    def test_car_cannot_use_small_space(self):
        for parking in self.parking_lots:

            # Fill both Large and both Medium spaces
            parking.allocate("V101", "Car", "10:00", "12:00")  # S2
            parking.allocate("V102", "Car", "10:00", "12:00")  # S3
            parking.allocate("V103", "Car", "10:00", "12:00")  # S5
            parking.allocate("V104", "Truck", "10:00", "12:00")  # S6

            # Only Small spaces remain free
            result = parking.allocate(
                "V105", "Car", "10:30", "13:00"
            )

            self.assertFalse(result["success"])



    def test_duplicate_vehicle(self):
        for parking in self.parking_lots:
            parking.allocate("V101", "Car", "10:00", "12:00")

            result = parking.allocate(
                "V101", "Truck", "10:30", "13:00"
            )

            self.assertFalse(result["success"])

    def test_unknown_departure(self):
        for parking in self.parking_lots:
            result = parking.depart("V999")
            self.assertFalse(result["success"])

    def test_invalid_departure_id(self):
        for parking in self.parking_lots:
            self.assertFalse(parking.depart(None)["success"])
            self.assertFalse(parking.depart("   ")["success"])

    def test_space_reuse(self):
        for parking in self.parking_lots:
            parking.allocate("V101", "Car", "10:00", "12:00")

            departure = parking.depart("V101")
            self.assertTrue(departure["success"])
            self.assertEqual(departure["space_id"], "S2")

            result = parking.allocate(
                "V102", "Motorcycle", "11:00", "13:00"
            )

            self.assertTrue(result["success"])
            self.assertEqual(result["space_id"], "S1")

    def test_invalid_vehicle_size(self):
        for parking in self.parking_lots:
            result = parking.allocate(
                "V101", "Bus", "10:00", "12:00"
            )

            self.assertFalse(result["success"])

    def test_invalid_vehicle_id(self):
        for parking in self.parking_lots:
            for vehicle_id in ["", "   ", None]:
                result = parking.allocate(
                    vehicle_id, "Car", "10:00", "12:00"
                )

                self.assertFalse(result["success"])

    def test_both_algorithms_give_same_results(self):
        requests = [
            ("V101", "Car"),
            ("V102", "Motorcycle"),
            ("V103", "Truck"),
            ("V104", "Car"),
            ("V105", "Motorcycle"),
            ("V106", "Truck"),
            ("V107", "Car")
        ]

        baseline_results = []
        optimized_results = []

        for vehicle_id, size in requests:
            baseline_results.append(
                self.baseline.allocate(
                    vehicle_id, size, "10:00", "12:00"
                )
            )

            optimized_results.append(
                self.optimized.allocate(
                    vehicle_id, size, "10:00", "12:00"
                )
            )

        # Both algorithms should make identical allocation decisions
        for baseline_result, optimized_result in zip(
            baseline_results, optimized_results
        ):
            self.assertEqual(
                baseline_result["success"],
                optimized_result["success"]
            )

            self.assertEqual(
                baseline_result.get("space_id"),
                optimized_result.get("space_id")
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
