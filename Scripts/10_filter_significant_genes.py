import pandas as pd

results = pd.read_csv("results/differential_expression_results.csv")

# Remove missing values
results = results.dropna()

# Filter significant genes
significant = results[
    (results["p_value"] < 0.05) &
    (abs(results["log2FC"]) > 1)
]

# Sort by significance
significant = significant.sort_values("p_value")

# Save
significant.to_csv("results/significant_genes.csv", index=False)

print("Total significant genes:", len(significant))
print("Top genes:")
print(significant.head())
