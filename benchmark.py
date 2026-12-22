
# Smart Parking Allocation
# Performance Benchmark: Baseline vs Optimized

import time
import tracemalloc
import csv
import gc
import platform
import sys

from statistics import mean

from parking_baseline import ParkingLotBaseline
from parking_optimized import ParkingLotOptimized


# --------------------------------------------------
# 1. Generate parking spaces
# --------------------------------------------------

def generate_spaces(number):

    sizes = ["Small", "Medium", "Large"]
    spaces = []

    for i in range(1, number + 1):

        spaces.append({
            "id": f"S{i}",
            "floor": ((i - 1) % 2) + 1,
            "size": sizes[(i - 1) % 3]
        })

    return spaces


# --------------------------------------------------
# 2. Generate identical arrival requests
# --------------------------------------------------

def generate_requests(number, demand):

    if demand == "low":
        total_requests = max(1, int(number * 0.30))

    else:
        total_requests = int(number * 1.20)

    vehicle_types = [
        "Motorcycle",
        "Car",
        "Truck",
        "Motorcycle",
        "Car"
    ]

    requests = []

    for i in range(1, total_requests + 1):

        vehicle_size = vehicle_types[(i - 1) % len(vehicle_types)]

        requests.append({
            "vehicle_id": f"V{i}",
            "size": vehicle_size
        })

    return requests


# --------------------------------------------------
# 3. Run one experiment
# --------------------------------------------------

def run_experiment(algorithm, number, demand, repetition):

    spaces = generate_spaces(number)
    requests = generate_requests(number, demand)

    gc.collect()

    # Measure memory used by the parking system
    tracemalloc.start()

    parking = algorithm(spaces)

    allocation_time = 0
    retrieval_time = 0
    departure_time = 0

    successful_vehicles = []

    successful_allocations = 0
    rejected_arrivals = 0

    successful_retrievals = 0
    successful_departures = 0

    # ----------------------------------------------
    # Allocation experiment
    # ----------------------------------------------

    for request in requests:

        start = time.perf_counter()

        result = parking.allocate(
            request["vehicle_id"],
            request["size"],
            "10:00",
            "12:00"
        )

        allocation_time += time.perf_counter() - start

        if result["success"]:

            successful_allocations += 1
            successful_vehicles.append(request["vehicle_id"])

        else:

            rejected_arrivals += 1

    # Measure utilization before departures
    utilization = (
        successful_allocations / number
    ) * 100

    # ----------------------------------------------
    # Retrieval experiment
    # ----------------------------------------------

    for vehicle_id in successful_vehicles:

        start = time.perf_counter()

        result = parking.find_vehicle(vehicle_id)

        retrieval_time += time.perf_counter() - start

        if result is not None:
            successful_retrievals += 1

    # ----------------------------------------------
    # Departure experiment
    # ----------------------------------------------

    for vehicle_id in successful_vehicles:

        start = time.perf_counter()

        result = parking.depart(vehicle_id)

        departure_time += time.perf_counter() - start

        if result["success"]:
            successful_departures += 1

    # ----------------------------------------------
    # Memory measurement
    # ----------------------------------------------

    current_memory, peak_memory = tracemalloc.get_traced_memory()

    tracemalloc.stop()

    total_arrivals = len(requests)

    rejection_rate = (
        rejected_arrivals / total_arrivals
    ) * 100

    # ----------------------------------------------
    # Return experimental measurements
    # ----------------------------------------------

    return {

        "repetition": repetition,

        "spaces": number,

        "arrival_requests": total_arrivals,

        "allocation_attempts": total_arrivals,

        "successful_allocations": successful_allocations,

        "rejected_arrivals": rejected_arrivals,

        "retrieval_attempts": len(successful_vehicles),

        "successful_retrievals": successful_retrievals,

        "departure_attempts": len(successful_vehicles),

        "successful_departures": successful_departures,

        "allocation_total_ms": allocation_time * 1000,

        "allocation_avg_ms": (
            allocation_time * 1000 / total_arrivals
        ),

        "retrieval_total_ms": retrieval_time * 1000,

        "retrieval_avg_ms": (
            retrieval_time * 1000 / len(successful_vehicles)
            if successful_vehicles else 0
        ),

        "departure_total_ms": departure_time * 1000,

        "departure_avg_ms": (
            departure_time * 1000 / len(successful_vehicles)
            if successful_vehicles else 0
        ),

        "memory_kb": peak_memory / 1024,

        "utilization_percent": utilization,

        "rejection_rate_percent": rejection_rate
    }


# --------------------------------------------------
# 4. Save CSV results
# --------------------------------------------------

def save_csv(filename, results):

    if not results:
        return

    with open(filename, "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )

        writer.writeheader()
        writer.writerows(results)


# --------------------------------------------------
# 5. Calculate average results
# --------------------------------------------------

def calculate_summary(raw_results):

    summary = []

    numeric_columns = [
        "arrival_requests",
        "allocation_attempts",
        "successful_allocations",
        "rejected_arrivals",
        "retrieval_attempts",
        "successful_retrievals",
        "departure_attempts",
        "successful_departures",
        "allocation_total_ms",
        "allocation_avg_ms",
        "retrieval_total_ms",
        "retrieval_avg_ms",
        "departure_total_ms",
        "departure_avg_ms",
        "memory_kb",
        "utilization_percent",
        "rejection_rate_percent"
    ]

    groups = {}

    for result in raw_results:

        key = (
            result["algorithm"],
            result["demand"],
            result["spaces"]
        )

        groups.setdefault(key, []).append(result)

    for key, measurements in groups.items():

        algorithm, demand, spaces = key

        row = {
            "algorithm": algorithm,
            "demand": demand,
            "spaces": spaces,
            "repetitions": len(measurements)
        }

        for column in numeric_columns:

            row[column] = mean(
                result[column] for result in measurements
            )

        summary.append(row)

    return summary


# --------------------------------------------------
# 6. Main benchmark
# --------------------------------------------------

def benchmark():

    algorithms = {
        "Baseline": ParkingLotBaseline,
        "Optimized": ParkingLotOptimized
    }

    sizes = [100, 500, 1000, 2000]

    demands = ["low", "peak"]

    repetitions = 3

    raw_results = []

    print("=" * 75)
    print("SMART PARKING ALLOCATION BENCHMARK")
    print("=" * 75)

    print("Python version:", sys.version.split()[0])
    print("Operating system:", platform.platform())
    print("Processor:", platform.processor())

    print("\nExperiment configuration:")
    print("Parking lot sizes:", sizes)
    print("Demand scenarios:", demands)
    print("Repetitions:", repetitions)

    # ----------------------------------------------
    # Run all experiments
    # ----------------------------------------------

    for demand in demands:

        for size in sizes:

            # Generate one identical workload for both algorithms
            for name, algorithm in algorithms.items():

                for repetition in range(1, repetitions + 1):

                    result = run_experiment(
                        algorithm,
                        size,
                        demand,
                        repetition
                    )

                    result["algorithm"] = name
                    result["demand"] = demand

                    raw_results.append(result)

                    print(
                        f"{name:10} | "
                        f"{demand:5} | "
                        f"Spaces: {size:4} | "
                        f"Run: {repetition} | "
                        f"Allocation: "
                        f"{result['allocation_avg_ms']:.6f} ms | "
                        f"Rejection: "
                        f"{result['rejection_rate_percent']:.2f}%"
                    )

    # ----------------------------------------------
    # Save individual measurements
    # ----------------------------------------------

    save_csv(
        "benchmark_raw_results.csv",
        raw_results
    )

    # ----------------------------------------------
    # Save average measurements
    # ----------------------------------------------

    summary_results = calculate_summary(raw_results)

    save_csv(
        "benchmark_results.csv",
        summary_results
    )

    # ----------------------------------------------
    # Final output
    # ----------------------------------------------

    print("\n" + "=" * 75)
    print("BENCHMARK COMPLETED SUCCESSFULLY")
    print("=" * 75)

    print("Individual measurements: benchmark_raw_results.csv")
    print("Average measurements: benchmark_results.csv")

    print("\nTotal experiments:", len(raw_results))
    print("Expected experiments:", 48)

    print("\nBoth CSV files have been saved.")


if __name__ == "__main__":
    benchmark()
