import pandas as pd

# Read descriptor dataset
df = pd.read_csv("drug_descriptors.csv")

reports = []

for _, row in df.iterrows():

    # --------------------------
    # Lipinski Rule
    # --------------------------

    violations = 0

    if row["Molecular Weight"] > 500:
        violations += 1

    if row["LogP"] > 5:
        violations += 1

    if row["H Bond Donors"] > 5:
        violations += 1

    if row["H Bond Acceptors"] > 10:
        violations += 1

    if violations == 0:
        lipinski = "PASS"
    elif violations == 1:
        lipinski = "BORDERLINE"
    else:
        lipinski = "FAIL"

    # --------------------------
    # Drug-Likeness
    # --------------------------

    if violations == 0:
        drug_like = "Excellent"
    elif violations == 1:
        drug_like = "Moderate"
    else:
        drug_like = "Poor"

    # --------------------------
    # Oral Absorption
    # --------------------------

    if row["TPSA"] <= 140:
        absorption = "High"
    else:
        absorption = "Low"

    # --------------------------
    # Lipophilicity
    # --------------------------

    logp = row["LogP"]

    if logp < 0:
        lipophilicity = "Very Low"

    elif logp < 2:
        lipophilicity = "Low"

    elif logp < 4:
        lipophilicity = "Moderate"

    elif logp <= 5:
        lipophilicity = "High"

    else:
        lipophilicity = "Very High"

    # --------------------------
    # Solubility (Approximation)
    # --------------------------

    if logp < 1:
        solubility = "High"

    elif logp < 3:
        solubility = "Moderate"

    else:
        solubility = "Low"

    # --------------------------
    # Flexibility
    # --------------------------

    rb = row["Rotatable Bonds"]

    if rb <= 5:
        flexibility = "Low"

    elif rb <= 10:
        flexibility = "Moderate"

    else:
        flexibility = "High"

    # --------------------------
    # Permeability
    # --------------------------

    if row["TPSA"] < 90:
        permeability = "Good"

    elif row["TPSA"] <= 140:
        permeability = "Moderate"

    else:
        permeability = "Poor"

    # --------------------------
    # Overall Comment
    # --------------------------

    if drug_like == "Excellent":
        overall = (
            "Good drug-like properties with favorable "
            "physicochemical characteristics."
        )

    elif drug_like == "Moderate":
        overall = (
            "Acceptable drug-like properties but some "
            "optimization may improve performance."
        )

    else:
        overall = (
            "Multiple physicochemical limitations may "
            "reduce oral drug-likeness."
        )

    reports.append({

        "Drug": row["Drug Name"],
        "Lipinski": lipinski,
        "Drug-Likeness": drug_like,
        "Oral Absorption": absorption,
        "Lipophilicity": lipophilicity,
        "Solubility": solubility,
        "Flexibility": flexibility,
        "Permeability": permeability,
        "Overall Assessment": overall

    })

report_df = pd.DataFrame(reports)

report_df.to_csv("drug_likeness_report.csv", index=False)

print(report_df)
print("\nDrug-Likeness Report Generated Successfully!")