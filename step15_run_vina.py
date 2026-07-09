import os
import subprocess
import pandas as pd

# ==========================================================
# Step 15 : Run AutoDock Vina Docking (Vina 1.2.7)
# ==========================================================

VINA = r"D:\AutoDock_Vina\vina.exe"

PROTEIN_FOLDER = "Proteins_PDBQT"
LIGAND_FOLDER = "Ligands_PDBQT"

OUTPUT_FOLDER = "Docking_Results"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# ----------------------------------------------------------
# Load grid box parameters
# ----------------------------------------------------------

gridbox = pd.read_csv("gridbox_parameters.csv")

results = []

print("=" * 70)
print("Running AutoDock Vina")
print("=" * 70)

# ----------------------------------------------------------
# Loop through proteins
# ----------------------------------------------------------

for protein_file in sorted(os.listdir(PROTEIN_FOLDER)):

    if not protein_file.endswith(".pdbqt"):
        continue

    protein_name = protein_file.replace("_clean.pdbqt", ".ent")

    row = gridbox[gridbox["Protein"] == protein_name]

    if row.empty:
        print(f"Grid box not found -> {protein_name}")
        continue

    center_x = row.iloc[0]["Center_X"]
    center_y = row.iloc[0]["Center_Y"]
    center_z = row.iloc[0]["Center_Z"]

    # Use at least 20 Å
    size_x = max(20, float(row.iloc[0]["Size_X"]))
    size_y = max(20, float(row.iloc[0]["Size_Y"]))
    size_z = max(20, float(row.iloc[0]["Size_Z"]))

    receptor = os.path.join(PROTEIN_FOLDER, protein_file)

    print("\n" + "=" * 70)
    print(f"Protein : {protein_file}")
    print("=" * 70)

    # ------------------------------------------------------
    # Loop through ligands
    # ------------------------------------------------------

    for ligand_file in sorted(os.listdir(LIGAND_FOLDER)):

        if not ligand_file.endswith(".pdbqt"):
            continue

        ligand_name = ligand_file.replace(".pdbqt", "")

        ligand = os.path.join(LIGAND_FOLDER, ligand_file)

        out_file = os.path.join(
            OUTPUT_FOLDER,
            f"{protein_name[:-4]}_{ligand_name}.pdbqt"
        )

        print(f"Docking {ligand_name}...")

        command = [

            VINA,

            "--receptor", receptor,
            "--ligand", ligand,

            "--center_x", str(center_x),
            "--center_y", str(center_y),
            "--center_z", str(center_z),

            "--size_x", str(size_x),
            "--size_y", str(size_y),
            "--size_z", str(size_z),

            "--out", out_file,

            "--cpu", "0",
            "--exhaustiveness", "8",
            "--num_modes", "9"
        ]

        process = subprocess.run(
            command,
            capture_output=True,
            text=True
        )

        affinity = None

        # ----------------------------------------------
        # Parse docking score from stdout
        # ----------------------------------------------

        if process.returncode == 0:

            for line in process.stdout.splitlines():

                cols = line.split()

                if len(cols) >= 2:

                    if cols[0] == "1":

                        try:
                            affinity = float(cols[1])
                            break
                        except:
                            pass

        if affinity is not None:

            print(f"✓ Best Affinity : {affinity:.3f} kcal/mol")

        else:

            print("✗ Docking failed")

            print("\nReturn code:")
            print(process.returncode)

            print("\nSTDOUT")
            print(process.stdout)

            print("\nSTDERR")
            print(process.stderr)

        results.append({

            "Protein": protein_name[:-4],
            "Ligand": ligand_name,
            "Affinity (kcal/mol)": affinity

        })

# ----------------------------------------------------------
# Save results
# ----------------------------------------------------------

results_df = pd.DataFrame(results)

results_df.to_csv(
    "docking_results.csv",
    index=False
)

print("\n")
print("=" * 70)
print("Docking Complete")
print("=" * 70)

print(results_df)