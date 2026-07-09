# AI Drug Discovery Pipeline

## Overview

An end-to-end computational drug discovery workflow built using Python, RDKit, AutoDock Vina, and PyMOL.

This project was designed to understand and automate the complete structure-based drug discovery process from molecular data collection to docking analysis and protein-ligand visualization.

The objective was not simply to perform molecular docking, but to understand every stage involved in modern computational drug discovery workflows.

---

## Pipeline Workflow

### Phase 1 — Molecular Data Preparation

- Step 1 — Drug Dataset Generation
- Step 2 — RDKit Molecular Descriptors
- Step 3 — Lipinski Drug-Likeness Analysis
- Step 4 — Morgan Fingerprint Generation
- Step 5 — Drug-Likeness Evaluation

### Phase 2 — Protein Library Construction

- Step 6 — Protein Library Creation
- Step 7 — Protein Structure Download
- Step 8 — Protein Analysis
- Step 9 — Protein Metadata Extraction

### Phase 3 — Molecular Docking Preparation

- Step 10 — 3D Ligand Generation
- Step 11 — Ligand PDBQT Preparation
- Step 12 — Protein Cleaning
- Step 13 — Protein PDBQT Preparation
- Step 14 — AutoDock Vina Grid Box Generation

### Phase 4 — Docking and Analysis

- Step 15 — AutoDock Vina Docking
- Step 16 — Binding Affinity Analysis
- Step 17 — Top Hit Identification
- Step 18 — Protein-Ligand Complex Preparation

### Phase 5 — Visualization

- Step 19 — Automated PyMOL Script Generation
- Step 20 — High Resolution Protein-Ligand Visualization

---

## Workflow Diagram

```text
Drug Dataset
     ↓
RDKit Descriptors
     ↓
Lipinski Analysis
     ↓
Fingerprint Generation
     ↓
Protein Library
     ↓
Protein Preparation
     ↓
Grid Box Generation
     ↓
AutoDock Vina Docking
     ↓
Binding Affinity Analysis
     ↓
Top Hit Selection
     ↓
PyMOL Visualization
```

---

## Technologies Used

- Python 3.11
- RDKit
- PubChemPy
- Biopython
- AutoDock Vina
- PyMOL
- Pandas
- NumPy
- Matplotlib

---

## Protein Library

| Protein | PDB ID | Application |
|----------|--------|-------------|
| HIV Protease | 1HVR | HIV |
| HMG-CoA Reductase | 1HWK | Hypercholesterolemia |
| SARS-CoV Main Protease | 3EML | Viral Infection |
| Cyclooxygenase-2 | 5IKR | Inflammation |
| SARS-CoV-2 Main Protease | 6LU7 | COVID-19 |

---

## Ligand Library

The docking library contains 10 commonly used drugs:

- Aspirin
- Ibuprofen
- Paracetamol
- Metformin
- Atorvastatin
- Omeprazole
- Losartan
- Fluoxetine
- Caffeine
- Amoxicillin

---

## Best Docking Results

| Rank | Protein | Ligand | Binding Affinity (kcal/mol) |
|------|---------|--------|-----------------------------|
| 1 | SARS-CoV Main Protease (3EML) | Atorvastatin | -9.98 |
| 2 | SARS-CoV Main Protease (3EML) | Losartan | -8.98 |
| 3 | Cyclooxygenase-2 (5IKR) | Fluoxetine | -8.67 |
| 4 | SARS-CoV Main Protease (3EML) | Amoxicillin | -8.59 |
| 5 | SARS-CoV Main Protease (3EML) | Fluoxetine | -8.56 |

---

## Example Visualizations

The pipeline automatically generates high-resolution PyMOL visualizations of docked protein-ligand complexes.

Examples include:

- SARS-CoV Main Protease + Atorvastatin
- Cyclooxygenase-2 + Fluoxetine
- SARS-CoV-2 Main Protease + Aspirin
- HMG-CoA Reductase + Losartan

---

## Repository Structure

```text
AI-Drug-Discovery-Pipeline/

├── Analysis/
├── Clean_Proteins/
├── Docking_Results/
├── Ligands_3D/
├── Ligands_PDBQT/
├── Ligands_SDF/
├── PDB_Files/
├── Proteins_PDBQT/
├── PyMOL_Scripts/
├── Visualization/

├── step1_*.py
├── step2_*.py
...
├── step20_*.py

├── drugs_dataset.csv
├── docking_results.csv
├── protein_library.csv
├── requirements.txt
└── README.md
```

---

## Key Features

- Fully automated workflow
- Batch molecular docking
- Automatic protein preparation
- Automatic ligand preparation
- Automated docking analysis
- Automated PyMOL visualization
- Reproducible pipeline

---

## Future Work

- Expansion to 20–25 therapeutic proteins
- Reference inhibitor library
- Lead optimization workflow
- Interaction fingerprint analysis
- Graph Neural Network integration
- AI-driven molecular optimization

---

## Author

### Dhrumit Chovatiya

MSc Organic Chemistry  
Computational Drug Discovery | Cheminformatics | Machine Learning

GitHub:
https://github.com/dhrumitchovatiya

LinkedIn:
https://www.linkedin.com/in/dhrumit-chovatiya/
