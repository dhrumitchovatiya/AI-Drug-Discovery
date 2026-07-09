import os
import pandas as pd
from Bio.PDB import PDBParser

folder = "PDB_Files"

parser = PDBParser(QUIET=True)

results = []

for file in os.listdir(folder):

    if not (file.endswith(".ent") or file.endswith(".pdb")):
        continue

    path = os.path.join(folder, file)

    structure = parser.get_structure(file, path)

    model = structure[0]

    chains = list(model.get_chains())

    chain_ids = ",".join(chain.id for chain in chains)

    residues = list(model.get_residues())

    protein_residues = 0
    water = 0
    ligands = []

    for residue in residues:

        hetflag = residue.id[0]

        if hetflag == " ":
            protein_residues += 1

        elif residue.get_resname() == "HOH":
            water += 1

        else:
            ligands.append(residue.get_resname())

    ligands = sorted(set(ligands))

    results.append({

        "Protein File": file,

        "Chains": len(chains),

        "Chain IDs": chain_ids,

        "Protein Residues": protein_residues,

        "Water Molecules": water,

        "Ligands Present": ", ".join(ligands) if ligands else "None",

        "Ligand Count": len(ligands)

    })

df = pd.DataFrame(results)

df.to_csv("protein_metadata.csv", index=False)

print(df)

print("\nProtein Metadata Generated Successfully!")
