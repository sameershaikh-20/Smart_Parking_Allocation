
# Smart Parking Allocation and Retrieval
# Approach B: Optimized using Min-Heap and Hash Map

import heapq


class ParkingLotOptimized:

    # Initialize parking spaces and heaps
    def __init__(self, spaces=None):

        if spaces is None:
            spaces = [
                {"id": "S1", "floor": 1, "size": "Small"},
                {"id": "S2", "floor": 1, "size": "Medium"},
                {"id": "S3", "floor": 1, "size": "Large"},
                {"id": "S4", "floor": 2, "size": "Small"},
                {"id": "S5", "floor": 2, "size": "Medium"},
                {"id": "S6", "floor": 2, "size": "Large"}
            ]

        self.spaces = {}

        self.available_heaps = {
            "Small": [],
            "Medium": [],
            "Large": []
        }

        self.vehicle_map = {}

        self.compatibility = {
            "Motorcycle": ["Small", "Medium", "Large"],
            "Car": ["Medium", "Large"],
            "Truck": ["Large"]
        }

        # Validate and initialize every parking space
        for space in spaces:

            new_space = space.copy()
            space_id = new_space.get("id")
            size = new_space.get("size")

            # Space IDs must follow the S1, S2, S3 format
            if (
                not isinstance(space_id, str)
                or not space_id.startswith("S")
                or not space_id[1:].isdigit()
                or int(space_id[1:]) <= 0
            ):
                raise ValueError("Invalid parking space ID")

            if space_id in self.spaces:
                raise ValueError("Duplicate parking space ID")

            if size not in self.available_heaps:
                raise ValueError("Invalid parking space size")

            if "floor" not in new_space:
                raise ValueError("Parking space floor is required")

            new_space["vehicle_id"] = None

            self.spaces[space_id] = new_space

            number = int(space_id[1:])

            # Add the free space to its size-specific min-heap
            heapq.heappush(
                self.available_heaps[size],
                (number, space_id)
            )

        # Display spaces in numeric order
        self.spaces = dict(
            sorted(
                self.spaces.items(),
                key=lambda item: int(item[0][1:])
            )
        )

    # Allocate a parking space using Min-Heap
    def allocate(self, vehicle_id, vehicle_size,
                 arrival_time, departure_time):

        # Validate vehicle ID
        if not isinstance(vehicle_id, str) or not vehicle_id.strip():
            return {
                "success": False,
                "message": "Invalid vehicle ID"
            }

        vehicle_id = vehicle_id.strip()

        # Validate vehicle size
        if vehicle_size not in self.compatibility:
            return {
                "success": False,
                "message": "Invalid vehicle size"
            }

        # Validate arrival time
        if not isinstance(arrival_time, str) or not arrival_time.strip():
            return {
                "success": False,
                "message": "Invalid arrival time"
            }

        # Validate departure time
        if not isinstance(departure_time, str) or not departure_time.strip():
            return {
                "success": False,
                "message": "Invalid departure time"
            }

        # Check for duplicate vehicle ID
        if vehicle_id in self.vehicle_map:
            return {
                "success": False,
                "message": "Duplicate vehicle ID"
            }

        # Find the minimum available space in each compatible heap
        candidates = []

        for size in self.compatibility[vehicle_size]:

            heap = self.available_heaps[size]

            if heap:
                candidates.append(heap[0])

        # No compatible space is available
        if not candidates:
            return {
                "success": False,
                "message": "No compatible parking space available"
            }

        # Select the globally lowest-numbered compatible space
        selected_number, selected_id = min(candidates)

        selected_size = self.spaces[selected_id]["size"]

        # Remove the selected space from its heap
        heapq.heappop(self.available_heaps[selected_size])

        # Update parking information
        space = self.spaces[selected_id]

        space["vehicle_id"] = vehicle_id
        space["vehicle_size"] = vehicle_size
        space["arrival_time"] = arrival_time.strip()
        space["departure_time"] = departure_time.strip()

        # Store vehicle-to-space mapping
        self.vehicle_map[vehicle_id] = selected_id

        return {
            "success": True,
            "space_id": selected_id,
            "message": "Parking space allocated successfully"
        }

    # Retrieve a vehicle using Hash Map
    def find_vehicle(self, vehicle_id):

        if not isinstance(vehicle_id, str) or not vehicle_id.strip():
            return None

        vehicle_id = vehicle_id.strip()

        space_id = self.vehicle_map.get(vehicle_id)

        if space_id is None:
            return None

        return self.spaces[space_id]

    # Release a parking space
    def depart(self, vehicle_id):

        if not isinstance(vehicle_id, str) or not vehicle_id.strip():
            return {
                "success": False,
                "message": "Invalid vehicle ID"
            }

        vehicle_id = vehicle_id.strip()

        space = self.find_vehicle(vehicle_id)

        if space is None:
            return {
                "success": False,
                "message": "Vehicle not found"
            }

        space_id = self.vehicle_map[vehicle_id]
        released_size = space["size"]
        released_number = int(space_id[1:])

        # Remove vehicle mapping
        del self.vehicle_map[vehicle_id]

        # Clear parking information
        space["vehicle_id"] = None
        space.pop("vehicle_size", None)
        space.pop("arrival_time", None)
        space.pop("departure_time", None)

        # Return the released space to its correct heap
        heapq.heappush(
            self.available_heaps[released_size],
            (released_number, space_id)
        )

        return {
            "success": True,
            "space_id": space_id,
            "message": "Parking space released successfully"
        }

    # Display current parking status
    def display_status(self):

        print("\nPARKING LOT STATUS")

        for space in self.spaces.values():

            print(
                space["id"],
                "| Floor:", space["floor"],
                "| Size:", space["size"],
                "| Vehicle:", space["vehicle_id"]
            )


# Demonstration
def main():

    parking = ParkingLotOptimized()

    vehicles = [
        ("V101", "Car", "10:00", "12:00"),
        ("V102", "Motorcycle", "10:05", "11:00"),
        ("V103", "Truck", "10:10", "13:00"),
        ("V104", "Car", "10:15", "11:30"),
        ("V105", "Motorcycle", "10:20", "12:30"),
        ("V106", "Truck", "10:25", "14:00"),
        ("V107", "Car", "10:30", "13:30")
    ]

    for vehicle in vehicles:

        result = parking.allocate(*vehicle)

        print(vehicle[0], result)

    parking.display_status()

    print("\nVehicle V102 departing:")
    print(parking.depart("V102"))

    print("\nNew vehicle V108 arriving:")
    print(
        parking.allocate(
            "V108", "Motorcycle", "11:00", "13:00"
        )
    )

    parking.display_status()


if __name__ == "__main__":
    main()
