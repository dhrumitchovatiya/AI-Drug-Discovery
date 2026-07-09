import pandas as pd
from rdkit import Chem
from rdkit.Chem import rdFingerprintGenerator

# Read dataset
df = pd.read_csv("drugs_dataset.csv")

# Create Morgan Fingerprint Generator
morgan_generator = rdFingerprintGenerator.GetMorganGenerator(
    radius=2,
    fpSize=2048
)

fingerprints = []

for _, row in df.iterrows():

    mol = Chem.MolFromSmiles(row["SMILES"])

    if mol is None:
        continue

    fp = morgan_generator.GetFingerprint(mol)

    # Convert fingerprint to list of 0s and 1s
    bit_list = list(fp)

    fingerprints.append(bit_list)

# Create DataFrame
fp_df = pd.DataFrame(fingerprints)

# Add Drug Name
fp_df.insert(0, "Drug Name", df["Drug Name"])

# Save
fp_df.to_csv("morgan_fingerprints.csv", index=False)

print(fp_df.head())

print("\nMorgan Fingerprints Created Successfully!")
print(f"Shape : {fp_df.shape}")