
import csv
import os
import matplotlib.pyplot as plt


# Read benchmark results
with open("benchmark_results.csv", "r") as file:
    reader = csv.DictReader(file)
    results = list(reader)


# Create output folder
os.makedirs("benchmark_graphs", exist_ok=True)


# Metrics to visualize
metrics = {
    "allocation_avg_ms": "Average Allocation Time (ms)",
    "retrieval_avg_ms": "Average Retrieval Time (ms)",
    "departure_avg_ms": "Average Departure Time (ms)",
    "memory_kb": "Peak Memory Usage (KB)"
}


# Generate one graph for each metric
for metric, title in metrics.items():

    plt.figure(figsize=(9, 5))

    for algorithm in ["Baseline", "Optimized"]:

        for demand in ["low", "peak"]:

            selected = [
                row for row in results
                if row["algorithm"] == algorithm
                and row["demand"] == demand
            ]

            selected.sort(
                key=lambda row: int(row["spaces"])
            )

            spaces = [
                int(row["spaces"]) for row in selected
            ]

            values = [
                float(row[metric]) for row in selected
            ]

            label = f"{algorithm} - {demand.capitalize()} demand"

            plt.plot(
                spaces,
                values,
                marker="o",
                label=label
            )

    plt.title(title)
    plt.xlabel("Number of Parking Spaces")
    plt.ylabel(title)
    plt.xticks([100, 500, 1000, 2000])
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    filename = metric.replace("_", "-") + ".png"

    plt.savefig(
        os.path.join("benchmark_graphs", filename),
        dpi=300
    )

    plt.close()

print("All benchmark graphs generated successfully!")

print("Location: benchmark_graphs/")
