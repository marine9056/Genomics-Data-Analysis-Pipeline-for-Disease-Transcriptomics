import pandas as pd
import numpy as np
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import os

# Load log-transformed data
df = pd.read_csv("data/processed/log_transformed_expression.csv")

# Separate gene column
gene_ids = df.iloc[:, 0]
data = df.iloc[:, 1:]

# Remove low-variance genes (optional but recommended)
variance = data.var(axis=1)
high_variance_genes = data[variance > 1]   # threshold can be adjusted

print("Original genes:", data.shape[0])
print("High variance genes:", high_variance_genes.shape[0])

# Transpose so samples are rows
data_transposed = high_variance_genes.T

# Standardize
scaler = StandardScaler()
scaled_data = scaler.fit_transform(data_transposed)

# PCA
pca = PCA(n_components=2)
principal_components = pca.fit_transform(scaled_data)

print("Explained variance ratio:", pca.explained_variance_ratio_)

# Create output folder
os.makedirs("results", exist_ok=True)

# Plot
plt.figure()
plt.scatter(principal_components[:, 0], principal_components[:, 1])
plt.xlabel("PC1")
plt.ylabel("PC2")
plt.title("PCA of RNA-seq Samples")
plt.savefig("results/pca_plot.png")
plt.show()

print("PCA plot saved in results folder.")
