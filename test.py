import os
import matplotlib.pyplot as plt
import pandas as pd

file_path_7 = "results/data/Chi2_vs_AC_frequency_tungsten_7_12m_taped.csv"
file_path_3 = "results/data/Chi2_vs_AC_frequency_tungsten_3_12m.csv"

if not os.path.exists(file_path_7) and os.path.exists(
    "Chi2_vs_AC_frequency_tungsten_7_12m_taped.csv"
):
    file_path_7 = "Chi2_vs_AC_frequency_tungsten_7_12m_taped.csv"

if not os.path.exists(file_path_3) and os.path.exists(
    "Chi2_vs_AC_frequency_tungsten_3_12m.csv"
):
    file_path_3 = "Chi2_vs_AC_frequency_tungsten_3_12m.csv"

df7 = pd.read_csv(file_path_7)
df3 = pd.read_csv(file_path_3)

# Filter out non-positive values so log-log scaling does not fail or omit points silently
df7 = df7[(df7.iloc[:, 0] > 0) & (df7.iloc[:, 1] > 0)]
df3 = df3[(df3.iloc[:, 0] > 0) & (df3.iloc[:, 1] > 0)]

x7, y7 = df7.iloc[:, 0].values, df7.iloc[:, 1].values
x3, y3 = df3.iloc[:, 0].values, df3.iloc[:, 1].values

plt.figure(figsize=(9, 6))

plt.scatter(
    x7,
    y7,
    color="tab:blue",
    s=30,
    marker="o",
    alpha=0.85,
    label="Tungsten 7 (12m, Taped)",
)

plt.scatter(
    x3,
    y3,
    color="tab:orange",
    s=30,
    marker="s",
    alpha=0.85,
    label="Tungsten 3 (12m)",
)

plt.xscale("log")
plt.yscale("log")

plt.xlabel("AC Frequency (Hz)", fontsize=11)
plt.ylabel(r"$\chi^{(2)}$", fontsize=11)
plt.title(r"$\chi^{(2)}$ vs. AC Frequency Comparison (Log-Log Scale)", fontsize=13)
plt.grid(True, which="both", linestyle="--", alpha=0.6)
plt.legend(fontsize=10, loc="best")

plt.tight_layout()
plt.show()