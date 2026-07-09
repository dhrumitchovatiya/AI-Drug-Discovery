import os
import numpy as np
import pandas as pd
from Bio.PDB import PDBParser

# ==========================================================
# Step 14 : Generate AutoDock Vina Grid Boxes
# ==========================================================

protein_folder = "PDB_Files"

parser = PDBParser(QUIET=True)

results = []

print("=" * 60)
print("Generating AutoDock Vina Grid Boxes")
print("=" * 60)

for file in os.listdir(protein_folder):

    if not (file.endswith(".pdb") or file.endswith(".ent")):
        continue

    protein_path = os.path.join(protein_folder, file)

    structure = parser.get_structure(file, protein_path)

    ligand_found = False

    for model in structure:
        for chain in model:
            for residue in chain:

                # -------------------------------
                # Skip protein residues
                # -------------------------------
                if residue.id[0] == " ":
                    continue

                # -------------------------------
                # Skip water
                # -------------------------------
                if residue.id[0].startswith("W"):
                    continue

                ligand_name = residue.get_resname()

                if ligand_name in [
                    "NA","CL","K","CA","MG",
                    "ZN","MN","FE","CU",
                    "SO4","PO4",

                    # amino acids / modified residues
                    "GLY",
                    "ALA",
                    "SER",
                    "THR",
                    "TYR",
                    "LYS",
                    "ARG",
                    "CSO",
                    "TPO"
                ]:
                    continue

                coords = np.array([atom.coord for atom in residue])

                if len(coords) == 0:
                    continue

                center = coords.mean(axis=0)

                xmin, ymin, zmin = coords.min(axis=0)
                xmax, ymax, zmax = coords.max(axis=0)

                padding = 8.0

                size_x = (xmax - xmin) + padding
                size_y = (ymax - ymin) + padding
                size_z = (zmax - zmin) + padding

                results.append({
                    "Protein": file,
                    "Ligand": ligand_name,
                    "Chain": chain.id,
                    "Center_X": round(float(center[0]), 3),
                    "Center_Y": round(float(center[1]), 3),
                    "Center_Z": round(float(center[2]), 3),
                    "Size_X": round(float(size_x), 3),
                    "Size_Y": round(float(size_y), 3),
                    "Size_Z": round(float(size_z), 3)
                })

                print(f"\nProtein : {file}")
                print(f"Ligand  : {ligand_name}")
                print(
                    f"Center  : "
                    f"({center[0]:.2f}, "
                    f"{center[1]:.2f}, "
                    f"{center[2]:.2f})"
                )

                ligand_found = True

                # Use only the first valid ligand
                break

            if ligand_found:
                break
        if ligand_found:
            break

    if not ligand_found:
        print(f"\nNo ligand found -> {file}")

df = pd.DataFrame(results)

df.to_csv("gridbox_parameters.csv", index=False)

print("\n" + "=" * 60)
print("Grid Box Parameters Saved!")
print("=" * 60)

print(df)