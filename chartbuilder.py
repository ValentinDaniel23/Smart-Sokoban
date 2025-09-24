import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Simulated Annealing
data1 = {
    "Test File": ["easy_map1", "easy_map2", "hard_map1", "hard_map2", "large_map1", "large_map2", "medium_map1", "medium_map2", "super_hard_map1"],
    "Algorithm": ["Simulated Annealing"] * 9,
    "Steps": [19, 11, 44, 39, 49, 134, 42, 77, 82],
    "Execution Time (s)": [0.01, 0.01, 0.10, 0.03, 1.03, 2.84, 0.23, 0.54, 0.81]
}

# LRTA* for repeat_limit = 5000
data2 = {
    "Test File": ["easy_map1", "easy_map2", "hard_map1", "hard_map2", "large_map1", "large_map2", "medium_map1", "medium_map2", "super_hard_map1"],
    "Algorithm": ["LRTA*"] * 9,
    "Steps": [19, 9, 31, 38, 29, 40, 21, 32, 53],
    "Execution Time (s)": [5.09, 3.63, 18.04, 19.61, 14.91, 104.71, 10.50, 19.33, 191.39]
}

# LRTA* for repeat_limit = 1
data3 = {
    "Test File": ["easy_map1", "easy_map2", "hard_map1", "hard_map2", "large_map1", "large_map2", "medium_map1", "medium_map2", "super_hard_map1"],
    "Algorithm": ["LRTA* (repeat_limit=1)"] * 9,
    "Steps": [73, 9, 140, 51, 85, 148, 78, 68, 135],
    "Execution Time (s)": [0.01, 0.00, 0.59, 0.66, 0.15, 9.03, 0.10, 1.31, 12.32]
}

df1 = pd.DataFrame(data1)
df2 = pd.DataFrame(data2)
df3 = pd.DataFrame(data3)

def plot_steps_comparison(df1, df2):
    plt.figure(figsize=(12, 6))
    x = np.arange(len(df1["Test File"]))
    width = 0.35

    plt.bar(x - width/2, df1["Steps"], width, label="Simulated Annealing", color="skyblue")
    plt.bar(x + width/2, df2["Steps"], width, label="LRTA*", color="orange")

    plt.xlabel("Test File")
    plt.ylabel("Number of Steps")
    plt.title("Number of Steps by Test File")
    plt.xticks(x, df1["Test File"], rotation=45)
    plt.legend()
    plt.tight_layout()
    plt.savefig("steps_comparison.png")
    plt.show()

def plot_execution_time_comparison_log(df1, df2):
    plt.figure(figsize=(12, 6))
    x = np.arange(len(df1["Test File"]))
    width = 0.35

    plt.bar(x - width/2, df1["Execution Time (s)"], width, label="Simulated Annealing", color="green")
    plt.bar(x + width/2, df2["Execution Time (s)"], width, label="LRTA*", color="red")

    plt.yscale("log")
    plt.yticks([10**-2, 10**-1, 10**0, 10**1, 10**2, 10**2.5],
               ["$10^{-2}$", "$10^{-1}$", "$10^{0}$", "$10^{1}$", "$10^{2}$", "$10^{2.5}$"])  # Etichete logaritmice
    plt.xlabel("Test File")
    plt.ylabel("Execution Time (s) [Log Scale]")
    plt.title("Execution Time by Test File (Log Scale)")
    plt.xticks(x, df1["Test File"], rotation=45)
    plt.legend()
    plt.tight_layout()
    plt.savefig("execution_time_comparison_log.png")
    plt.show()

plot_steps_comparison(df1, df3)
plot_execution_time_comparison_log(df1, df3)