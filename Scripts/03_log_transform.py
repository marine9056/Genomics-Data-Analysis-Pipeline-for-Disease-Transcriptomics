import pandas as pd
import numpy as np
import os

input_file = "data/raw/GSE60424_GEOSubmit_FC1to11_normalized_counts.txt"
output_file = "data/processed/log_transformed_expression.csv"

df = pd.read_csv(input_file, sep="\t")

# Separate gene column
gene_ids = df.iloc[:, 0]
expression_data = df.iloc[:, 1:]

# Log2 transform
log_data = np.log2(expression_data + 1)

# Combine back
log_df = pd.concat([gene_ids, log_data], axis=1)

# Save
os.makedirs("data/processed", exist_ok=True)
log_df.to_csv(output_file, index=False)

print("Log transformation complete.")
