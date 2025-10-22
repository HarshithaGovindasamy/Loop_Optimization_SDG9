# Loop Optimization in Python (SDG 9: Innovation)

## Project Overview
This mini-project demonstrates various **loop optimization techniques** applied to array computations in Python.  
It focuses on:

- **Loop Unrolling**  
- **Loop Fusion/Fission**  
- **Invariant Code Motion**  

The project measures execution times for each technique and visualizes the performance improvements.  
This aligns with **SDG 9: Industry, Innovation, and Infrastructure**, by demonstrating efficient computational practices.

---

## Project Structure

1. Make sure **Python 3** is installed on your system.  
2. Install required library **matplotlib**:

```bash
pip install matplotlib

Open your terminal in the project folder.

Run the main script:

python main.py


Outputs:

Terminal: Execution times and computed sums for each technique.

results.csv: Stores execution times in a structured format.

results_graph.png: A bar graph showing the performance of each optimization.

Optimization Techniques Explained

Loop Unrolling
Reduces loop overhead by processing multiple elements per iteration.

Loop Fusion/Fission
Combines or splits loops to improve cache usage and reduce redundant iterations.

Invariant Code Motion
Moves computations that don’t change outside the loop to save repeated operations.

Key Benefits

Demonstrates measurable performance improvements using optimization techniques.

Visualizes the impact of optimizations via graphs.

Easy to run on any system with Python, no compilation needed.


Loop_Optimization_Python/
├── main.py # Main script to run all optimizations and measure performance
├── optimized.py # Implementation of optimized techniques
├── results.csv # Generated CSV with execution times
├── results_graph.png # Generated bar graph visualizing performance
└── README.md # Project documentation

