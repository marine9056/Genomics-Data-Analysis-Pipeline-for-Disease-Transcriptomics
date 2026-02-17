import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load data
expr = pd.read_csv("data/processed/log_transformed_expression.csv", index_col=0)
expr = expr.T

metadata = pd.read_csv("data/processed/metadata.csv", encoding="latin1")
metadata["sample"] = metadata["sample"].astype(str).str.strip()

sig = pd.read_csv("results/significant_genes.csv")

# Select top genes
top_genes = sig["gene"].head(20)

# Subset expression
expr["sample"] = expr.index
merged = expr.merge(metadata, on="sample")

data = merged[top_genes]
data.index = merged["condition"]

# Plot heatmap
plt.figure(figsize=(10,6))
sns.heatmap(data.T, cmap="viridis")
plt.title("Top Differentially Expressed Genes")
plt.tight_layout()

plt.savefig("results/heatmap_significant_genes.png")
plt.show()

print("Heatmap created.")
