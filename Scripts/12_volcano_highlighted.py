import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

results = pd.read_csv("results/differential_expression_results.csv")

# Remove missing values
results = results.dropna()

# Significance criteria
results["significant"] = (
    (results["p_value"] < 0.05) &
    (abs(results["log2FC"]) > 1)
)

plt.figure(figsize=(8,6))

# Plot non-significant genes
non_sig = results[results["significant"] == False]
plt.scatter(non_sig["log2FC"], -np.log10(non_sig["p_value"]), alpha=0.3)

# Plot significant genes
sig = results[results["significant"] == True]
plt.scatter(sig["log2FC"], -np.log10(sig["p_value"]))

plt.xlabel("Log2 Fold Change")
plt.ylabel("-Log10 P-value")
plt.title("Volcano Plot: Healthy vs Type 1 Diabetes")

plt.tight_layout()
plt.savefig("results/volcano_plot_highlighted.png")
plt.show()

print("Updated volcano plot saved.")
