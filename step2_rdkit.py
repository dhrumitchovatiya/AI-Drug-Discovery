import pandas as pd
from rdkit import Chem
from rdkit.Chem import Descriptors
from rdkit.Chem import Lipinski
from rdkit.Chem import Crippen
from rdkit.Chem import rdMolDescriptors

# Read dataset
df = pd.read_csv("drugs_dataset.csv")

descriptor_data = []

for _, row in df.iterrows():

    smiles = row["SMILES"]
    mol = Chem.MolFromSmiles(smiles)

    if mol is None:
        continue

    descriptor_data.append({

        # Original Information
        "Drug Name": row["Drug Name"],
        "CID": row["CID"],
        "SMILES": smiles,

        # Basic Properties
        "Molecular Weight": Descriptors.MolWt(mol),
        "Exact Molecular Weight": Descriptors.ExactMolWt(mol),
        "LogP": Crippen.MolLogP(mol),
        "TPSA": rdMolDescriptors.CalcTPSA(mol),

        # Lipinski Properties
        "H Bond Donors": Lipinski.NumHDonors(mol),
        "H Bond Acceptors": Lipinski.NumHAcceptors(mol),
        "Rotatable Bonds": Lipinski.NumRotatableBonds(mol),

        # Structural Properties
        "Heavy Atoms": Lipinski.HeavyAtomCount(mol),
        "Ring Count": Lipinski.RingCount(mol),
        "Aromatic Rings": Lipinski.NumAromaticRings(mol),
        "Aliphatic Rings": Lipinski.NumAliphaticRings(mol),
        "Saturated Rings": Lipinski.NumSaturatedRings(mol),

        # Atom Counts
        "Carbon Atoms": sum(atom.GetAtomicNum() == 6 for atom in mol.GetAtoms()),
        "Nitrogen Atoms": sum(atom.GetAtomicNum() == 7 for atom in mol.GetAtoms()),
        "Oxygen Atoms": sum(atom.GetAtomicNum() == 8 for atom in mol.GetAtoms()),
        "Sulfur Atoms": sum(atom.GetAtomicNum() == 16 for atom in mol.GetAtoms()),
        "Fluorine Atoms": sum(atom.GetAtomicNum() == 9 for atom in mol.GetAtoms()),
        "Chlorine Atoms": sum(atom.GetAtomicNum() == 17 for atom in mol.GetAtoms()),

        # Complexity
        "Fraction CSP3": rdMolDescriptors.CalcFractionCSP3(mol),
        "MolMR": Crippen.MolMR(mol),

        # Topology
        "Atom Count": mol.GetNumAtoms(),
        "Bond Count": mol.GetNumBonds()

    })

descriptor_df = pd.DataFrame(descriptor_data)

descriptor_df.to_csv("drug_descriptors.csv", index=False)

print(descriptor_df)

print("\nDescriptor dataset created successfully!")
print(f"Total Molecules : {len(descriptor_df)}")
print(f"Total Features  : {descriptor_df.shape[1]}")