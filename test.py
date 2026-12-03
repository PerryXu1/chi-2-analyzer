import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# File paths for the two datasets
file_path_2 = "results/data/Chi2_vs_AC_frequency_tungsten_2.csv"
file_path_6 = "results/data/Chi2_vs_AC_frequency_tungsten_6_southampton.csv"

# Fallbacks to root if not found in results/data/
if not os.path.exists(file_path_2) and os.path.exists(
    "Chi2_vs_AC_frequency_tungsten_2.csv"
):
    file_path_2 = "Chi2_vs_AC_frequency_tungsten_2.csv"

if not os.path.exists(file_path_6) and os.path.exists(
    "Chi2_vs_AC_frequency_tungsten_6_southampton.csv"
):
    file_path_6 = "Chi2_vs_AC_frequency_tungsten_6_southampton.csv"

# Load datasets
df2 = pd.read_csv(file_path_2)
df6 = pd.read_csv(file_path_6)

# Extract columns
x2, y2 = df2.iloc[:, 0].values, df2.iloc[:, 1].values
x6, y6 = df6.iloc[:, 0].values, df6.iloc[:, 1].values

# Filter out non-positive values
mask2 = (x2 > 0) & (y2 > 0)
mask6 = (x6 > 0) & (y6 > 0)

x2, y2 = x2[mask2], y2[mask2]
x6, y6 = x6[mask6], y6[mask6]

# Plotting with scatter on linear scale
plt.figure(figsize=(9, 6))

plt.scatter(
    x2,
    y2,
    color="tab:blue",
    s=30,
    marker="o",
    alpha=0.8,
    label="Tungsten (45m)",
)

plt.scatter(
    x6,
    y6,
    color="tab:orange",
    s=30,
    marker="s",
    alpha=0.8,
    label="Southampton (Pria)",
)

plt.xlabel("AC Frequency (Hz)", fontsize=11)
plt.ylabel(r"$\chi^{(2)}$", fontsize=11)
plt.title(r"$\chi^{(2)}$ vs. AC Frequency Comparison (Linear Scale)", fontsize=13)
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend(fontsize=10, loc="best")

plt.tight_layout()
plt.show()