import os
import subprocess

# Folder containing cleaned proteins
input_folder = "Clean_Proteins"

# Output folder
output_folder = "Proteins_PDBQT"

os.makedirs(output_folder, exist_ok=True)

print("=" * 60)
print("Preparing Protein PDBQT Files")
print("=" * 60)

for file in os.listdir(input_folder):

    if not file.endswith(".pdb"):
        continue

    input_file = os.path.join(input_folder, file)

    output_name = file.replace(".pdb", "")
    output_base = os.path.join(output_folder, output_name)

    print(f"\nPreparing {file}...")

    command = [
        "mk_prepare_receptor",
        "--read_pdb", input_file,
        "-o", output_base,
        "-p"
    ]

    result = subprocess.run(command, capture_output=True, text=True)

    if result.returncode == 0:
        print("✓ Success")
    else:
        print("✗ Failed")
        print(result.stderr)

print("\nProtein Preparation Finished!")
