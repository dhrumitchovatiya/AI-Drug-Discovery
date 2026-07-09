import os
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================================
# Step 16 : Docking Analysis & Visualization
# ==========================================================

RESULT_FILE = "docking_results.csv"

OUTPUT_FOLDER = "Analysis"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

print("=" * 70)
print("STEP 16 : Docking Analysis")
print("=" * 70)

# ----------------------------------------------------------
# Load Results
# ----------------------------------------------------------

df = pd.read_csv(RESULT_FILE)

print("\nDocking Results Loaded")
print(df.head())

# ----------------------------------------------------------
# Pivot Table
# ----------------------------------------------------------

pivot = df.pivot(
    index="Protein",
    columns="Ligand",
    values="Affinity (kcal/mol)"
)

pivot.to_csv(
    os.path.join(OUTPUT_FOLDER,
                 "docking_results_pivot.csv")
)

# ----------------------------------------------------------
# Heatmap
# ----------------------------------------------------------

fig, ax = plt.subplots(figsize=(12,6))

heat = ax.imshow(
    pivot.values,
    aspect="auto"
)

ax.set_xticks(range(len(pivot.columns)))
ax.set_xticklabels(
    pivot.columns,
    rotation=45,
    ha="right"
)

ax.set_yticks(range(len(pivot.index)))
ax.set_yticklabels(pivot.index)

plt.colorbar(
    heat,
    label="Binding Affinity (kcal/mol)"
)

plt.title("Protein-Ligand Docking Heatmap")

plt.tight_layout()

plt.savefig(
    os.path.join(
        OUTPUT_FOLDER,
        "docking_heatmap.png"
    ),
    dpi=300
)

plt.close()

print("✓ Heatmap Saved")

# ----------------------------------------------------------
# Top 10 Hits
# ----------------------------------------------------------

top10 = df.sort_values(
    "Affinity (kcal/mol)"
).head(10)

top10.to_csv(
    os.path.join(
        OUTPUT_FOLDER,
        "top10_hits.csv"
    ),
    index=False
)

print("✓ Top 10 Hits Saved")

# ----------------------------------------------------------
# Ligand Ranking
# ----------------------------------------------------------

ligand_rank = (
    df.groupby("Ligand")
      ["Affinity (kcal/mol)"]
      .mean()
      .sort_values()
      .reset_index()
)

ligand_rank.columns = [
    "Ligand",
    "Average Affinity"
]

ligand_rank.to_csv(
    os.path.join(
        OUTPUT_FOLDER,
        "ligand_ranking.csv"
    ),
    index=False
)

print("✓ Ligand Ranking Saved")

# ----------------------------------------------------------
# Protein Ranking
# ----------------------------------------------------------

protein_rank = (
    df.groupby("Protein")
      ["Affinity (kcal/mol)"]
      .mean()
      .sort_values()
      .reset_index()
)

protein_rank.columns = [
    "Protein",
    "Average Affinity"
]

protein_rank.to_csv(
    os.path.join(
        OUTPUT_FOLDER,
        "protein_ranking.csv"
    ),
    index=False
)

print("✓ Protein Ranking Saved")

# ----------------------------------------------------------
# Best Binding Bar Plot
# ----------------------------------------------------------

plt.figure(figsize=(10,6))

labels = (
    top10["Protein"]
    + "\n"
    + top10["Ligand"]
)

plt.barh(
    labels,
    top10["Affinity (kcal/mol)"]
)

plt.xlabel("Binding Affinity (kcal/mol)")
plt.title("Top 10 Docking Hits")

plt.gca().invert_yaxis()

plt.tight_layout()

plt.savefig(
    os.path.join(
        OUTPUT_FOLDER,
        "best_binding_barplot.png"
    ),
    dpi=300
)

plt.close()

print("✓ Bar Plot Saved")

# ----------------------------------------------------------
# Summary Report
# ----------------------------------------------------------

best = df.loc[
    df["Affinity (kcal/mol)"].idxmin()
]

summary = []

summary.append("=" * 50)
summary.append("Docking Summary")
summary.append("=" * 50)

summary.append("")
summary.append(f"Total Docking Runs : {len(df)}")

summary.append(
    f"Average Affinity : {df['Affinity (kcal/mol)'].mean():.3f}"
)

summary.append("")
summary.append(
    f"Best Protein : {best['Protein']}"
)

summary.append(
    f"Best Ligand : {best['Ligand']}"
)

summary.append(
    f"Best Score : {best['Affinity (kcal/mol)']:.3f} kcal/mol"
)

summary.append("")
summary.append("Top 10 Hits")
summary.append("-" * 50)

for _, row in top10.iterrows():

    summary.append(
        f"{row['Protein']:10s}"
        f" {row['Ligand']:15s}"
        f"{row['Affinity (kcal/mol)']:.3f}"
    )

with open(
    os.path.join(
        OUTPUT_FOLDER,
        "docking_summary.txt"
    ),
    "w"
) as f:

    f.write("\n".join(summary))

print("✓ Summary Report Saved")

# ----------------------------------------------------------
# Print Results
# ----------------------------------------------------------

print("\n")
print("=" * 70)
print("TOP 10 DOCKING HITS")
print("=" * 70)

print(top10)

print("\nAnalysis Complete")

print("\nFiles Generated:")

print("Analysis/")
print("│")
print("├── docking_heatmap.png")
print("├── best_binding_barplot.png")
print("├── docking_results_pivot.csv")
print("├── ligand_ranking.csv")
print("├── protein_ranking.csv")
print("├── top10_hits.csv")
print("└── docking_summary.txt")