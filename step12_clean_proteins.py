import os
from Bio.PDB import PDBParser, PDBIO, Select

# ==========================
# Input & Output Folders
# ==========================

input_folder = "PDB_Files"
output_folder = "Clean_Proteins"

os.makedirs(output_folder, exist_ok=True)

# ==========================
# Protein Cleaner
# ==========================

class ProteinSelect(Select):

    def accept_chain(self, chain):
        # Keep only Chain A
        return chain.id == "A"

    def accept_residue(self, residue):

        # Remove water molecules
        if residue.get_resname() == "HOH":
            return False

        # Remove hetero atoms (ligands, ions, sugars)
        if residue.id[0] != " ":
            return False

        return True


parser = PDBParser(QUIET=True)
io = PDBIO()

print("=" * 60)
print("Cleaning Protein Structures")
print("=" * 60)

for file in os.listdir(input_folder):

    if not (file.endswith(".pdb") or file.endswith(".ent")):
        continue

    print(f"\nCleaning {file}...")

    structure = parser.get_structure(
        file,
        os.path.join(input_folder, file)
    )

    io.set_structure(structure)

    output_file = os.path.join(
        output_folder,
        os.path.splitext(file)[0] + "_clean.pdb"
    )

    io.save(output_file, ProteinSelect())

    print("✓ Saved:", output_file)

print("\nAll Proteins Cleaned Successfully!")
