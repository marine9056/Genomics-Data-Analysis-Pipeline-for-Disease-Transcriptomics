import pandas as pd
import numpy as np
from scipy.stats import ttest_ind
import matplotlib.pyplot as plt

# Load data
data = pd.read_csv("data/processed/log_transformed_expression.csv", index_col=0)
data = data.T

metadata = pd.read_csv("data/processed/metadata.csv", encoding="latin1")
metadata["sample"] = metadata["sample"].astype(str).str.strip()
metadata["condition"] = metadata["condition"].astype(str).str.strip()

# Merge
data["sample"] = data.index
merged = data.merge(metadata, on="sample")

# Select comparison groups
group1 = merged[merged["condition"] == "Healthy Control"]
group2 = merged[merged["condition"] == "Type 1 Diabetes"]

# Remove metadata columns
group1 = group1.drop(columns=["sample", "condition"])
group2 = group2.drop(columns=["sample", "condition"])

group1 = group1.select_dtypes(include=["number"])
group2 = group2.select_dtypes(include=["number"])

# Compute statistics
p_values = []
log2_fc = []

for gene in group1.columns:
    stat, p = ttest_ind(group1[gene], group2[gene], equal_var=False)
    p_values.append(p)
    log2_fc.append(group2[gene].mean() - group1[gene].mean())

results = pd.DataFrame({
    "gene": group1.columns,
    "log2FC": log2_fc,
    "p_value": p_values
})

results["-log10_p"] = -np.log10(results["p_value"])

# Save results
results.to_csv("results/differential_expression_results.csv", index=False)

print("Differential expression analysis completed.")
