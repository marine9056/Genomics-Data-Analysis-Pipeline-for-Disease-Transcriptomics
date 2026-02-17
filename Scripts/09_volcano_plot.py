import pandas as pd
import matplotlib.pyplot as plt

results = pd.read_csv("results/differential_expression_results.csv")

plt.figure(figsize=(8,6))

plt.scatter(results["log2FC"], results["-log10_p"], alpha=0.5)

plt.xlabel("Log2 Fold Change")
plt.ylabel("-Log10 P-value")
plt.title("Volcano Plot: Healthy vs Type 1 Diabetes")

plt.tight_layout()
plt.savefig("results/volcano_plot.png")
plt.show()

print("Volcano plot created.")
