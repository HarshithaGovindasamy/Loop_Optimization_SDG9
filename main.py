# main.py
import time
from optimized import sum_unrolled, sum_fused, sum_code_motion
import csv
import matplotlib.pyplot as plt

# Prepare large array
arr = list(range(1, 100001))  # 1 to 100,000

# Function to measure execution time
def measure(func, *args):
    start = time.time()
    result = func(*args)
    end = time.time()
    return result, end - start

# Store results
results = []

# Unoptimized
res, t = measure(sum, arr)
print(f"Unoptimized sum: {res}, Time: {t:.6f}s")
results.append(["Unoptimized", t])

# Loop Unrolling
res, t = measure(sum_unrolled, arr)
print(f"Loop Unrolled sum: {res}, Time: {t:.6f}s")
results.append(["Loop Unrolled", t])

# Fusion/Fission
(res_sum, res_sq), t = measure(sum_fused, arr)
print(f"Fusion sum: {res_sum}, Sum of squares: {res_sq}, Time: {t:.6f}s")
results.append(["Fusion/Fission", t])

# Code Motion
res, t = measure(sum_code_motion, arr, 5)
print(f"Code Motion sum: {res}, Time: {t:.6f}s")
results.append(["Code Motion", t])

# Save results to CSV
with open("results.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Technique", "Execution_Time(s)"])
    writer.writerows(results)
print("\nResults saved to results.csv")

# Generate bar graph of execution times
techniques = [r[0] for r in results]
times = [r[1] for r in results]

plt.figure(figsize=(8,5))
plt.bar(techniques, times, color=['red','blue','green','orange'])
plt.ylabel("Execution Time (s)")
plt.title("Loop Optimization Techniques Performance")
plt.savefig("results_graph.png")  # Save graph as PNG
plt.show()
print("Graph saved as results_graph.png")
