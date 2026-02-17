import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import os

# Load log-transformed data
df = pd.read_csv("data/processed/log_transformed_expression.csv")

# Separate gene names and expression data
gene_ids = df.iloc[:, 0]
data = df.iloc[:, 1:]

# Compute variance for each gene
gene_variance = data.var(axis=1)

# Select top 50 most variable genes
top_genes_idx = gene_variance.sort_values(ascending=False).head(50).index
top_data = data.loc[top_genes_idx]
top_gene_names = gene_ids.loc[top_genes_idx]

# Set gene names as index
top_data.index = top_gene_names

# Create output directory
os.makedirs("results", exist_ok=True)

# Plot heatmap
plt.figure(figsize=(12, 8))
sns.heatmap(
    top_data,
    cmap="viridis",
    xticklabels=False,
    yticklabels=True
)
plt.title("Heatmap of Top 50 Variable Genes")
plt.tight_layout()
plt.savefig("results/heatmap_top50_genes.png", dpi=300)
plt.show()

print("Heatmap saved to results/heatmap_top50_genes.png")
