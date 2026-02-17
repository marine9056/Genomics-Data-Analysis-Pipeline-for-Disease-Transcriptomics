import pandas as pd
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA

# Load expression data
data = pd.read_csv("data/processed/log_transformed_expression.csv", index_col=0)
data = data.T

# Load metadata safely
metadata = pd.read_csv("data/processed/metadata.csv", encoding="latin1")
metadata["sample"] = metadata["sample"].astype(str).str.strip()
metadata["condition"] = metadata["condition"].astype(str).str.strip()

# Merge
data["sample"] = data.index
merged = data.merge(metadata, on="sample")

# Prepare PCA input
X = merged.drop(columns=["sample", "condition"], errors="ignore")
X = X.select_dtypes(include=["number"])
y = merged["condition"]

# PCA
pca = PCA(n_components=2)
components = pca.fit_transform(X)

# Plot
plt.figure(figsize=(8,6))

for condition in y.unique():
    idx = y == condition
    plt.scatter(components[idx, 0], components[idx, 1], label=condition)

plt.xlabel("PC1")
plt.ylabel("PC2")
plt.title("PCA of Gene Expression (Colored by Condition)")
plt.legend()
plt.tight_layout()

plt.savefig("results/pca_condition_clusters.png")
plt.show()

print("PCA with metadata completed.")
