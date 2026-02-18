# 🧬 Transcriptomic Disease Analysis Using RNA-seq  
## A Reproducible Bioinformatics Pipeline for Differential Gene Expression

---

## 🔬 Project Overview

This repository presents a complete computational pipeline for analyzing human RNA-seq gene expression data across disease conditions. The workflow transforms high-dimensional transcriptomic data into biologically interpretable results using statistical modeling, dimensionality reduction, and visualization.

The project demonstrates how computational genomics methods identify disease-associated transcriptional signatures from large-scale gene expression datasets.

---

## 🎯 Scientific Objective

- Identify genes significantly altered between disease and healthy samples  
- Reveal global transcriptomic structure across biological conditions  
- Demonstrate a reproducible RNA-seq analysis workflow  

---

## 🧪 Dataset Characteristics

| Feature | Description |
|---|---|
| Organism | Homo sapiens |
| Tissue | Whole Blood |
| Genes | ~50,000 |
| Samples | 135 |
| Conditions | Healthy Control, Type 1 Diabetes, Multiple Sclerosis, Sepsis |
| Data Type | Normalized RNA-seq counts |

---

# ⚙️ Computational Pipeline

---

## 📥 1. Data Loading & Quality Inspection
**Tools:** Python, Pandas  

- Structured gene expression matrix
- Data integrity validation
- Preparation for statistical processing

---

## 📊 2. Variance Stabilization
**Method:** Log Transformation  

RNA-seq data exhibits skewed distributions and high variance. Log transformation stabilizes expression variance and improves comparability across samples.

**Outcome**
- Normalized expression matrix  
- Reduced heteroscedasticity  

---

## 📉 3. Principal Component Analysis
**Tools:** Scikit-learn, Matplotlib  

Dimensionality reduction reveals dominant sources of transcriptomic variation and sample clustering patterns.

### PCA Global Structure
![PCA Plot](results/pca_plot.png)

### PCA Colored by Biological Condition
![PCA Condition Clusters](results/pca_condition_clusters.png)

**Interpretation**
- Samples cluster according to biological condition  
- Disease status drives major transcriptomic variation  

---

## 🔗 4. Metadata Integration

Biological annotations were linked with gene expression profiles to enable condition-specific analysis.

**Outcome**
- Disease status mapping  
- Sample annotation integration  

---

## 🧪 5. Differential Expression Analysis
**Statistical Test:** Gene-wise comparison between Healthy Control and Type 1 Diabetes  

### Selection Criteria
- p-value < 0.05  
- |log2 fold change| > 1  

**Key Result**
- 31 significantly dysregulated genes identified  

---

## 🌋 6. Genome-Wide Significance Visualization

### Volcano Plot — All Genes
![Volcano Plot](results/volcano_plot.png)

### Volcano Plot — Significant Genes Highlighted
![Highlighted Volcano Plot](results/volcano_plot_highlighted.png)

**Interpretation**
- Left region → downregulated genes  
- Right region → upregulated genes  
- Higher position → stronger statistical significance  

---

## 🔥 7. Expression Pattern Visualization

### Top Variable Genes Heatmap
![Top Genes Heatmap](results/heatmap_top50_genes.png)

### Significant Genes Heatmap
![Significant Genes Heatmap](results/heatmap_significant_genes.png)

**Interpretation**
Significant genes display clear expression differences between disease and control samples.

---

# 🧾 Key Scientific Findings

- Disease conditions exhibit distinct transcriptomic signatures  
- Differential expression analysis identifies biologically meaningful genes  
- Significant genes separate disease and healthy samples  
- Pipeline extracts structure from high-dimensional transcriptomic data  

---

# 📁 Repository Structure

```
data/
  raw/                   Original expression data
  processed/             Cleaned data + metadata

Scripts/
  Data preprocessing
  PCA analysis
  Differential expression
  Visualization

results/
  PCA plots
  Volcano plots
  Heatmaps
  Statistical results
```

---

# 🧠 Methodological Significance

This project implements core computational genomics techniques used in modern transcriptomic research:

- High-dimensional data preprocessing  
- Variance stabilization  
- Dimensionality reduction  
- Statistical differential expression testing  
- Biological interpretation through visualization  

The workflow can be extended for biomarker discovery, disease classification, and pathway analysis.

---

# 🔁 Reproducibility

All analyses are implemented as modular Python scripts. The complete workflow can be reproduced by executing scripts sequentially from preprocessing to visualization.

---

# 🚀 Future Directions

- Multiple testing correction (FDR control)  
- Functional enrichment analysis  
- Gene annotation mapping  
- Machine learning disease prediction  
- Automated workflow execution  

---

## 👨‍💻 Author
Haseeb Ur Rehman  
Bioinformatics | Computational Biology | Transcriptomics
