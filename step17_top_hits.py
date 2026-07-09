import os
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================================
# Step 17 : Select Top Docking Hits
# ==========================================================

INPUT = "docking_results.csv"
OUTPUT = "Step17_TopHits"

os.makedirs(OUTPUT, exist_ok=True)

print("="*70)
print("STEP 17 : TOP DOCKING HIT ANALYSIS")
print("="*70)

df = pd.read_csv(INPUT)

# --------------------------------------------------
# Top 5 Overall
# --------------------------------------------------

top5 = df.sort_values("Affinity (kcal/mol)").head(5)

top5.to_csv(
    os.path.join(OUTPUT, "top5_overall.csv"),
    index=False
)

print("\nTop 5 Overall")
print(top5)

# --------------------------------------------------
# Best ligand for each protein
# --------------------------------------------------

best_protein = (
    df.sort_values("Affinity (kcal/mol)")
      .groupby("Protein")
      .first()
      .reset_index()
)

best_protein.to_csv(
    os.path.join(OUTPUT, "best_per_protein.csv"),
    index=False
)

# --------------------------------------------------
# Best protein for each ligand
# --------------------------------------------------

best_ligand = (
    df.sort_values("Affinity (kcal/mol)")
      .groupby("Ligand")
      .first()
      .reset_index()
)

best_ligand.to_csv(
    os.path.join(OUTPUT, "best_per_ligand.csv"),
    index=False
)

# --------------------------------------------------
# Statistics
# --------------------------------------------------

stats = []

stats.append("="*50)
stats.append("Docking Statistics")
stats.append("="*50)
stats.append(f"Total Docking Runs : {len(df)}")
stats.append(f"Average Score      : {df['Affinity (kcal/mol)'].mean():.3f}")
stats.append(f"Best Score         : {df['Affinity (kcal/mol)'].min():.3f}")
stats.append(f"Worst Score        : {df['Affinity (kcal/mol)'].max():.3f}")
stats.append(f"Median Score       : {df['Affinity (kcal/mol)'].median():.3f}")
stats.append(f"Std Dev            : {df['Affinity (kcal/mol)'].std():.3f}")

with open(
    os.path.join(OUTPUT, "docking_statistics.txt"),
    "w"
) as f:
    f.write("\n".join(stats))

# --------------------------------------------------
# Histogram
# --------------------------------------------------

plt.figure(figsize=(8,5))

plt.hist(
    df["Affinity (kcal/mol)"],
    bins=12
)

plt.xlabel("Binding Affinity (kcal/mol)")
plt.ylabel("Frequency")
plt.title("Distribution of Docking Scores")

plt.tight_layout()

plt.savefig(
    os.path.join(OUTPUT, "score_distribution.png"),
    dpi=300
)

plt.close()

print("\nFiles Generated")
print("---------------------------")
print("top5_overall.csv")
print("best_per_protein.csv")
print("best_per_ligand.csv")
print("docking_statistics.txt")
print("score_distribution.png")

print("\nStep 17 Completed.")