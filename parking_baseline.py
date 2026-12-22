
# Smart Parking Allocation and Retrieval
# Approach A: Baseline using Linear Search


class ParkingLotBaseline:

    # Initialize parking spaces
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

        self.spaces = []

        # Copy spaces and initialize their occupancy
        for space in spaces:

            new_space = space.copy()
            new_space["vehicle_id"] = None

            self.spaces.append(new_space)

        # Sort by numeric space ID
        # This ensures S2 comes before S10
        def space_sort_key(space):

            space_id = str(space["id"])

            if space_id.startswith("S") and space_id[1:].isdigit():
                return (0, int(space_id[1:]))

            return (1, space_id)

        self.spaces.sort(key=space_sort_key)

        # Vehicle and parking-space compatibility
        self.compatibility = {
            "Motorcycle": ["Small", "Medium", "Large"],
            "Car": ["Medium", "Large"],
            "Truck": ["Large"]
        }

    # Find a vehicle using Linear Search
    def find_vehicle(self, vehicle_id):

        if not isinstance(vehicle_id, str):
            return None

        vehicle_id = vehicle_id.strip()

        if not vehicle_id:
            return None

        for space in self.spaces:

            if space["vehicle_id"] == vehicle_id:
                return space

        return None

    # Allocate a parking space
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
        if self.find_vehicle(vehicle_id) is not None:
            return {
                "success": False,
                "message": "Duplicate vehicle ID"
            }

        # Linear search through spaces in numeric order
        for space in self.spaces:

            # Check availability and vehicle compatibility
            if (
                space["vehicle_id"] is None
                and space["size"] in self.compatibility[vehicle_size]
            ):

                space["vehicle_id"] = vehicle_id
                space["vehicle_size"] = vehicle_size
                space["arrival_time"] = arrival_time.strip()
                space["departure_time"] = departure_time.strip()

                return {
                    "success": True,
                    "space_id": space["id"],
                    "message": "Parking space allocated successfully"
                }

        # No compatible space found
        return {
            "success": False,
            "message": "No compatible parking space available"
        }

    # Release a parking space
    def depart(self, vehicle_id):

        # Validate vehicle ID
        if not isinstance(vehicle_id, str) or not vehicle_id.strip():
            return {
                "success": False,
                "message": "Invalid vehicle ID"
            }

        vehicle_id = vehicle_id.strip()

        # Find the vehicle using Linear Search
        space = self.find_vehicle(vehicle_id)

        if space is None:
            return {
                "success": False,
                "message": "Vehicle not found"
            }

        released_space = space["id"]

        # Clear the occupied space
        space["vehicle_id"] = None
        space.pop("vehicle_size", None)
        space.pop("arrival_time", None)
        space.pop("departure_time", None)

        return {
            "success": True,
            "space_id": released_space,
            "message": "Parking space released successfully"
        }

    # Display current parking status
    def display_status(self):

        print("\nPARKING LOT STATUS")

        for space in self.spaces:

            print(
                space["id"],
                "| Floor:", space["floor"],
                "| Size:", space["size"],
                "| Vehicle:", space["vehicle_id"]
            )


# Demonstration
def main():

    parking = ParkingLotBaseline()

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
