from pubchempy import get_compounds
import pandas as pd

# Top 10 approved drugs
drugs = [
    "Aspirin",
    "Ibuprofen",
    "Paracetamol",
    "Metformin",
    "Atorvastatin",
    "Amoxicillin",
    "Omeprazole",
    "Losartan",
    "Fluoxetine",
    "Caffeine"
]

# Empty list to store data
drug_data = []

for drug in drugs:
    try:
        compound = get_compounds(drug, "name")[0]

        drug_data.append({
            "Drug Name": drug,
            "IUPAC Name": compound.iupac_name,
            "CID": compound.cid,
            "Molecular Formula": compound.molecular_formula,
            "Molecular Weight": compound.molecular_weight,
            "Connectivity SMILES": compound.connectivity_smiles,
            "SMILES": compound.smiles,
            "InChI": compound.inchi,
            "InChIKey": compound.inchikey,
            "XLogP": compound.xlogp,
            "TPSA": compound.tpsa
        })

        print(f"✓ {drug} downloaded")

    except Exception as e:
        print(f"✗ Could not retrieve {drug}")
        print(e)

# Convert to DataFrame
df = pd.DataFrame(drug_data)

# Save dataset
df.to_csv("drugs_dataset.csv", index=False)

print("\nDataset created successfully!")
print(df)
