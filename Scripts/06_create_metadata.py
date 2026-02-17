import pandas as pd

data = pd.read_csv(
    "data/raw/GSE60424_GEOSubmit_FC1to11_normalized_counts.txt",
    sep="\t"
)

samples = data.columns[1:]

metadata = pd.DataFrame()
metadata["sample"] = samples

metadata.to_csv("data/metadata/sample_metadata_template.csv", index=False)

print("Metadata template created successfully.")

