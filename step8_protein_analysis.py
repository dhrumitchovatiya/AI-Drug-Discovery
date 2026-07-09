import os
import pandas as pd
from Bio.PDB import PDBParser

# Protein folder
folder = "PDB_Files"

parser = PDBParser(QUIET=True)

protein_data = []

for file in os.listdir(folder):

    if file.endswith(".ent") or file.endswith(".pdb"):

        path = os.path.join(folder, file)

        structure = parser.get_structure(file, path)

        model = structure[0]

        chains = len(list(model.get_chains()))

        residues = sum(1 for residue in model.get_residues())

        atoms = sum(1 for atom in model.get_atoms())

        hetero = sum(
            1
            for residue in model.get_residues()
            if residue.id[0] != " "
        )

        water = sum(
            1
            for residue in model.get_residues()
            if residue.get_resname() == "HOH"
        )

        protein_data.append({

            "Protein File": file,
            "Chains": chains,
            "Residues": residues,
            "Atoms": atoms,
            "Hetero Residues": hetero,
            "Water Molecules": water

        })

df = pd.DataFrame(protein_data)

df.to_csv("protein_analysis.csv", index=False)

print(df)

print("\nProtein Analysis Completed Successfully!")