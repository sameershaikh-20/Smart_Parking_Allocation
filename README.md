# Smart Parking Allocation and Retrieval System

## Case Study No. 101 – Data Structures and Algorithms

**Programming Language:** Python  
**Project Type:** DSA Academic Case Study

---

## 1. Project Overview

The Smart Parking Allocation and Retrieval System is a Python-based project that demonstrates how different data structures and algorithms can be used to solve a parking allocation problem efficiently.

The system assigns an available parking space to an arriving vehicle based on its size and retrieves the assigned space when the vehicle departs.

Two approaches are implemented and compared:

- **Approach A:** Linear Search using a List.
- **Approach B:** Min-Heaps and Hash Map.

The main objective is to compare their time complexity, memory usage, and actual performance through testing and benchmarking.

## 2. Problem Statement

Design a parking allocation system that:

1. Allocates a suitable free parking space to an arriving vehicle.
2. Selects the lowest-numbered compatible parking space.
3. Retrieves a vehicle's assigned parking space.
4. Releases a parking space when a vehicle departs.
5. Rejects an allocation if no compatible space is available.

## 3. Parking Facility

The demonstration facility contains exactly **2 floors and 6 parking spaces**.

| Space ID | Space Size | Floor |
|---|---|---|
| S1 | Small | 1 |
| S2 | Medium | 1 |
| S3 | Large | 1 |
| S4 | Small | 2 |
| S5 | Medium | 2 |
| S6 | Large | 2 |

### Vehicle Compatibility

| Vehicle Type | Compatible Spaces |
|---|---|
| Motorcycle | Small, Medium, Large |
| Car | Medium, Large |
| Truck | Large |

### Allocation Policy

The system follows a deterministic greedy allocation policy.

It selects the lowest-numbered available compatible parking space for each arriving vehicle.

If no compatible space is available, the request is rejected.

## 4. Data Structures Used

### A. List (Baseline Approach)

The baseline implementation stores parking spaces in a list.

- Searches spaces sequentially.
- Checks availability and vehicle compatibility.
- Selects the first suitable space.
- Uses linear searching for vehicle retrieval.

### B. Min-Heap (Optimized Approach)

The optimized implementation uses three separate Min-Heaps:

- Small-space Min-Heap.
- Medium-space Min-Heap.
- Large-space Min-Heap.

Each heap stores free spaces ordered by their space number.

For allocation, the system examines the minimum element of every compatible heap and selects the globally lowest-numbered compatible space.

Heap insertion and removal take O(log N) time.

### C. Hash Map (Optimized Approach)

The Hash Map stores:

`vehicle_id → assigned parking space`

It provides average O(1) lookup time for vehicle retrieval.

When a vehicle departs, its mapping is removed and its released parking space is inserted back into the appropriate Min-Heap.

## 5. Algorithms Implemented

### Approach A – Linear Search

1. Start from the first parking space.
2. Check whether the space is free.
3. Check whether it is compatible with the vehicle.
4. Allocate the first matching space.
5. If no match is found, reject the request.

### Approach B – Min-Heaps + Hash Map

1. Identify the heaps compatible with the vehicle.
2. Examine the minimum element of each compatible heap.
3. Select the lowest-numbered compatible space.
4. Remove the selected space from its heap.
5. Assign the space to the vehicle.
6. Store the vehicle ID and assigned space in the Hash Map.

For departure, the system retrieves the assigned space through the Hash Map, releases it, and inserts it back into the correct Min-Heap.

## 6. Time Complexity Analysis

Let N represent the total number of parking spaces.

| Operation | Linear Search | Min-Heaps + Hash Map |
|---|---|---|
| Allocation | O(N) | O(log N) |
| Retrieval | O(N) | O(1) average |
| Departure | O(N) | O(log N) |

### Space Complexity

**Baseline:** O(N) for storing parking-space information.

**Optimized:** O(N) for parking-space information, heaps, and vehicle mappings. The optimized implementation requires additional auxiliary memory.

## 7. Correctness Invariants

The following invariants are maintained:

1. A parking space cannot be assigned to more than one vehicle.
2. Every vehicle must be assigned a compatible parking space.
3. The Hash Map must point to the correct occupied parking space.
4. Every free space must appear exactly once in its corresponding heap.
5. Occupied spaces must not appear in any free-space heap.
6. A released parking space must become available for future allocation.

## 8. Project Structure

The project contains the following main files:

| File | Description |
|---|---|
| `parking_baseline.py` | Linear Search implementation |
| `parking_optimized.py` | Min-Heaps and Hash Map implementation |
| `test_parking.py` | Unit testing |
| `validate_parking.py` | Independent oracle validation |
| `benchmark.py` | Performance benchmarking |
| `plot_benchmark.py` | Benchmark graph generation |
| `benchmark_raw_results.csv` | Raw benchmark measurements |
| `benchmark_results.csv` | Average benchmark results |
| `graphs/` | Generated benchmark graphs |
| `README.md` | Project documentation |

## 9. Requirements

- Python 3.9 or later recommended.
- Python standard library.
- No external Python packages are required for the core algorithms and tests.

If graph generation requires Matplotlib, install it using:

```bash
python3 -m pip install matplotlib
```

## 10. How to Run the Project

Open the terminal and navigate to the project directory:

```bash
cd Smart_Parking_Allocation
```

### Run the Baseline Algorithm

```bash
python3 parking_baseline.py
```

### Run the Optimized Algorithm

```bash
python3 parking_optimized.py
```

### Run Unit Tests

```bash
python3 -m unittest test_parking -v
```

### Run Independent Validation

```bash
python3 validate_parking.py
```

### Run Benchmark Experiments

```bash
python3 benchmark.py
```

### Generate Benchmark Graphs

```bash
python3 plot_benchmark.py
```

## 11. Testing and Validation Results

The project was tested using normal, boundary, and invalid input cases.

### Unit Testing

**Result: 12 out of 12 tests passed.**

The tests cover:

- Normal allocation.
- Full parking facility.
- Vehicle compatibility.
- Duplicate vehicle IDs.
- Invalid vehicle types.
- Invalid vehicle IDs.
- Unknown vehicle departure.
- Space reuse after departure.
- Consistency between both implementations.

### Independent Oracle Validation

The independent oracle validation completed successfully.

- Expected allocation results matched the baseline implementation.
- Expected allocation results matched the optimized implementation.
- Departure and released-space reuse were verified.
- Checked parking invariants were satisfied.

## 12. Benchmarking and Performance Analysis

The two approaches were compared under low-demand and peak-demand scenarios.

### Benchmark Environment

- Python version: 3.9.6.
- Operating system: macOS.
- Processor architecture: ARM.
- Parking-space sizes: 100, 500, 1,000, and 2,000.
- Repetitions: 3 per experiment.

### Demand Scenarios

| Scenario | Utilization | Rejection Rate |
|---|---|---|
| Low Demand | 30% | 0% |
| Peak Demand | 100% | 16.67% |

### Selected Benchmark Results

At 2,000 parking spaces under peak demand:

| Metric | Baseline | Optimized |
|---|---:|---:|
| Average Allocation Time | 0.05877 ms | 0.00152 ms |
| Average Retrieval Time | 0.02029 ms | 0.00024 ms |
| Average Departure Time | 0.01916 ms | 0.00109 ms |
| Memory Usage | 858.62 KB | 1050.70 KB |

### Observations

1. The optimized approach demonstrated lower allocation time.
2. Hash Map lookup improved vehicle retrieval performance.
3. Min-Heap operations improved allocation and space-release performance.
4. The optimized approach used more memory because of its additional data structures.
5. The experimental results generally supported the theoretical complexity analysis.

### Benchmark Limitation

The benchmark uses synthetic parking spaces and motorcycle-only requests. The actual demonstration facility contains two floors and six parking spaces.

The measurements are machine-dependent and should be interpreted as experimental results rather than universal performance guarantees.

## 13. Conclusion

This case study demonstrates the importance of selecting appropriate data structures and algorithms for solving real-world problems.

The Linear Search approach is simple to implement but requires O(N) time for allocation and retrieval.

The optimized approach combines three Min-Heaps with a Hash Map to improve allocation, retrieval, and departure performance.

The benchmark results show that the optimized approach performs better for larger test scenarios, although it requires additional memory.

Therefore, the project demonstrates how algorithm design, data structures, complexity analysis, correctness testing, and empirical benchmarking can be combined to evaluate different solutions to the same problem.

---

