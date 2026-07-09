import os

# ==========================================================
# Step 19 : Generate PyMOL Visualization Scripts
# ==========================================================

PROTEIN_FOLDER = "Clean_Proteins"
DOCKING_FOLDER = "Docking_Results"

SCRIPT_FOLDER = "PyMOL_Scripts"
VISUAL_FOLDER = "Visualization"

os.makedirs(SCRIPT_FOLDER, exist_ok=True)
os.makedirs(VISUAL_FOLDER, exist_ok=True)

print("=" * 70)
print("Generating PyMOL Visualization Scripts")
print("=" * 70)

count = 0

for docked_file in sorted(os.listdir(DOCKING_FOLDER)):

    if not docked_file.endswith(".pdbqt"):
        continue

    # ------------------------------------------------------
    # Protein name extraction
    # ------------------------------------------------------

    protein = docked_file.split("_")[0]

    protein_file = os.path.abspath(
        os.path.join(
            PROTEIN_FOLDER,
            protein + "_clean.pdb"
        )
    )

    ligand_file = os.path.abspath(
        os.path.join(
            DOCKING_FOLDER,
            docked_file
        )
    )

    script_name = docked_file.replace(
        ".pdbqt",
        ".pml"
    )

    script_path = os.path.join(
        SCRIPT_FOLDER,
        script_name
    )

    image_name = docked_file.replace(
        ".pdbqt",
        ""
    )

    image_path = os.path.abspath(
        os.path.join(
            VISUAL_FOLDER,
            image_name
        )
    )

    # PyMOL prefers forward slashes
    protein_file = protein_file.replace("\\", "/")
    ligand_file = ligand_file.replace("\\", "/")
    image_path = image_path.replace("\\", "/")

    with open(script_path, "w") as f:

        f.write("reinitialize\n")

        # Load structures
        f.write(f'load "{protein_file}"\n')
        f.write(f'load "{ligand_file}"\n')

        # Clear default view
        f.write("hide everything\n")

        # Protein visualization
        f.write("show cartoon\n")
        f.write("color cyan\n")

        # Ligand visualization
        f.write("select ligand, organic\n")
        f.write("show sticks, ligand\n")
        f.write("util.cbag ligand\n")

        # Focus on ligand
        f.write("zoom ligand, 15\n")

        # Appearance
        f.write("bg_color white\n")
        f.write("set antialias, 2\n")
        f.write("set ray_shadows, off\n")
        f.write("set depth_cue, off\n")
        f.write("set specular, off\n")

        # Render image
        f.write("ray 2400,1800\n")

        # Save image
        f.write(f'png {image_path}, dpi=300\n')

        # Exit PyMOL
        f.write("quit\n")

    count += 1

print()
print("=" * 70)
print(f"Generated Scripts : {count}")
print(f"Scripts Folder    : {SCRIPT_FOLDER}")
print(f"Output Folder     : {VISUAL_FOLDER}")
print("=" * 70)