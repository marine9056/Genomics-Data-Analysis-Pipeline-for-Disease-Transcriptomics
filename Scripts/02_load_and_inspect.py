import pandas as pd

# Load data
file_path = "data/raw/GSE60424_GEOSubmit_FC1to11_normalized_counts.txt"

df = pd.read_csv(file_path, sep="\t")

print("Shape of dataset:", df.shape)
print("\nFirst 5 rows:")
print(df.head())

print("\nChecking for missing values:")
print(df.isnull().sum().sum())
