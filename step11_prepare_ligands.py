import os
import subprocess

input_folder = "Ligands_SDF"
output_folder = "Ligands_PDBQT"

os.makedirs(output_folder, exist_ok=True)

print("=" * 60)
print("Preparing Ligands with Meeko")
print("=" * 60)

for file in os.listdir(input_folder):

    if not file.endswith(".sdf"):
        continue

    input_file = os.path.join(input_folder, file)

    output_file = os.path.join(
        output_folder,
        file.replace(".sdf", ".pdbqt")
    )

    print(f"\nPreparing {file}")

    command = [
        "mk_prepare_ligand",
        "-i",
        input_file,
        "-o",
        output_file
    ]

    result = subprocess.run(
        command,
        capture_output=True,
        text=True
    )

    if result.returncode == 0:

        print("✓ Success")

    else:

        print("✗ Failed")

        print("\nSTDOUT:")
        print(result.stdout)

        print("\nSTDERR:")
        print(result.stderr)

print("\nLigand Preparation Finished!")