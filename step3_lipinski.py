import pandas as pd
from rdkit import Chem
from rdkit.Chem import Descriptors
from rdkit.Chem import Crippen
from rdkit.Chem import Lipinski

# Read dataset
df = pd.read_csv("drugs_dataset.csv")

results = []

for _, row in df.iterrows():

    mol = Chem.MolFromSmiles(row["SMILES"])

    if mol is None:
        continue

    mw = Descriptors.MolWt(mol)
    logp = Crippen.MolLogP(mol)
    hbd = Lipinski.NumHDonors(mol)
    hba = Lipinski.NumHAcceptors(mol)

    violations = 0

    if mw > 500:
        violations += 1

    if logp > 5:
        violations += 1

    if hbd > 5:
        violations += 1

    if hba > 10:
        violations += 1

    if violations == 0:
        status = "Pass"
    elif violations == 1:
        status = "Borderline"
    else:
        status = "Fail"

    results.append({
        "Drug": row["Drug Name"],
        "Molecular Weight": round(mw, 2),
        "LogP": round(logp, 2),
        "H Bond Donors": hbd,
        "H Bond Acceptors": hba,
        "Violations": violations,
        "Status": status
    })

lipinski_df = pd.DataFrame(results)

lipinski_df.to_csv("lipinski_analysis.csv", index=False)

print(lipinski_df)

print("\nLipinski analysis completed successfully!")