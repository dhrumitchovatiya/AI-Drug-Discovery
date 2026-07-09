import pandas as pd

# Protein library for virtual screening

proteins = [

    {
        "Protein": "Cyclooxygenase-1",
        "Gene": "PTGS1",
        "PDB_ID": "1CQE",
        "Disease": "Pain & Inflammation",
        "Category": "Inflammation"
    },

    {
        "Protein": "Cyclooxygenase-2",
        "Gene": "PTGS2",
        "PDB_ID": "5IKR",
        "Disease": "Pain & Inflammation",
        "Category": "Inflammation"
    },

    {
        "Protein": "HMG-CoA Reductase",
        "Gene": "HMGCR",
        "PDB_ID": "1HWK",
        "Disease": "High Cholesterol",
        "Category": "Cardiovascular"
    },

    {
        "Protein": "Angiotensin Converting Enzyme",
        "Gene": "ACE",
        "PDB_ID": "1O86",
        "Disease": "Hypertension",
        "Category": "Cardiovascular"
    },

    {
        "Protein": "Angiotensin II Receptor",
        "Gene": "AGTR1",
        "PDB_ID": "4YAY",
        "Disease": "Hypertension",
        "Category": "Cardiovascular"
    },

    {
        "Protein": "AMP-activated Protein Kinase",
        "Gene": "AMPK",
        "PDB_ID": "4CFE",
        "Disease": "Diabetes",
        "Category": "Metabolic"
    },

    {
        "Protein": "EGFR",
        "Gene": "EGFR",
        "PDB_ID": "1M17",
        "Disease": "Cancer",
        "Category": "Cancer"
    },

    {
        "Protein": "VEGFR2",
        "Gene": "KDR",
        "PDB_ID": "3VO3",
        "Disease": "Cancer",
        "Category": "Cancer"
    },

    {
        "Protein": "Acetylcholinesterase",
        "Gene": "ACHE",
        "PDB_ID": "4EY7",
        "Disease": "Alzheimer's Disease",
        "Category": "Neurology"
    },

    {
        "Protein": "Serotonin Transporter",
        "Gene": "SLC6A4",
        "PDB_ID": "6DZY",
        "Disease": "Depression",
        "Category": "Neurology"
    },

    {
        "Protein": "Adenosine A2A Receptor",
        "Gene": "ADORA2A",
        "PDB_ID": "3EML",
        "Disease": "CNS Stimulation",
        "Category": "Neurology"
    },

    {
        "Protein": "Penicillin Binding Protein",
        "Gene": "PBP",
        "PDB_ID": "2EX6",
        "Disease": "Bacterial Infection",
        "Category": "Antibacterial"
    },

    {
        "Protein": "Dihydrofolate Reductase",
        "Gene": "DHFR",
        "PDB_ID": "1RX2",
        "Disease": "Bacterial Infection",
        "Category": "Antibacterial"
    },

    {
        "Protein": "HIV Protease",
        "Gene": "PR",
        "PDB_ID": "1HVR",
        "Disease": "HIV",
        "Category": "Antiviral"
    },

    {
        "Protein": "SARS-CoV-2 Main Protease",
        "Gene": "Mpro",
        "PDB_ID": "6LU7",
        "Disease": "COVID-19",
        "Category": "Antiviral"
    }

]

df = pd.DataFrame(proteins)

df.to_csv("protein_library.csv", index=False)

print(df)

print("\nProtein Library Created Successfully!")
print(f"Total Proteins : {len(df)}")