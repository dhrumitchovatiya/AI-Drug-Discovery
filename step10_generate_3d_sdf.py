import os
import pandas as pd
from rdkit import Chem
from rdkit.Chem import AllChem
from rdkit.Chem import SDWriter

# ==========================
# Load Drug Dataset
# ==========================

df = pd.read_csv("drugs_dataset.csv")

# ==========================
# Output Folder
# ==========================

output_folder = "Ligands_SDF"
os.makedirs(output_folder, exist_ok=True)

print("=" * 60)
print("Generating 3D Ligands (SDF)")
print("=" * 60)

# ==========================
# Generate 3D Structures
# ==========================

for _, row in df.iterrows():

    drug_name = row["Drug Name"]
    smiles = row["SMILES"]

    print(f"\nProcessing: {drug_name}")

    # Create molecule
    mol = Chem.MolFromSmiles(smiles)

    if mol is None:
        print("Invalid SMILES")
        continue

    # Add Hydrogens
    mol = Chem.AddHs(mol)

    # Generate 3D Coordinates
    status = AllChem.EmbedMolecule(
        mol,
        AllChem.ETKDGv3()
    )

    if status != 0:
        print("3D embedding failed")
        continue

    # Optimize Geometry
    try:
        AllChem.MMFFOptimizeMolecule(mol)
    except:
        print("MMFF optimization failed")

    # Save SDF
    filename = drug_name.replace(" ", "_") + ".sdf"

    sdf_path = os.path.join(output_folder, filename)

    writer = SDWriter(sdf_path)
    writer.write(mol)
    writer.close()

    print("Saved:", sdf_path)

print("\nAll 3D SDF Ligands Generated Successfully!")