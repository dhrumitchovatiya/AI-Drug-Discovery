import os
import shutil

# ==========================================================
# Step 18 : Prepare Protein-Ligand Complexes
# ==========================================================

PROTEIN_FOLDER = "Proteins_PDBQT"
DOCKING_FOLDER = "Docking_Results"

OUTPUT_FOLDER = "Complexes_PDBQT"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

print("="*70)
print("STEP 18 : Preparing Docked Complexes")
print("="*70)

count = 0

for docked in os.listdir(DOCKING_FOLDER):

    if not docked.endswith(".pdbqt"):
        continue

    protein_name = docked.split("_")[0]

    receptor = os.path.join(
        PROTEIN_FOLDER,
        protein_name + "_clean.pdbqt"
    )

    ligand = os.path.join(
        DOCKING_FOLDER,
        docked
    )

    if not os.path.exists(receptor):
        print(f"Protein not found : {protein_name}")
        continue

    output = os.path.join(
        OUTPUT_FOLDER,
        docked.replace(".pdbqt","_complex.pdbqt")
    )

    with open(output,"w") as outfile:

        with open(receptor) as f:
            outfile.write(f.read())

        outfile.write("\n")

        with open(ligand) as f:
            outfile.write(f.read())

    count += 1

    print(f"✓ {protein_name}")

print("\n")
print("="*70)
print(f"Complexes Generated : {count}")
print("="*70)