import os
import pandas as pd
from Bio.PDB import PDBList

# Read protein library
df = pd.read_csv("protein_library.csv")

# Create folder
folder = "PDB_Files"

os.makedirs(folder, exist_ok=True)

pdbl = PDBList()

for pdb_id in df["PDB_ID"]:

    print(f"Downloading {pdb_id}...")

    pdbl.retrieve_pdb_file(
        pdb_id,
        pdir=folder,
        file_format="pdb"
    )

print("\nAll Protein Structures Downloaded Successfully!")