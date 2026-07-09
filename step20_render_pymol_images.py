import os
import subprocess

# ==========================================================
# Step 20 : Render Docking Images using PyMOL
# ==========================================================

# Change this if your pymol.exe is elsewhere
PYMOL = r"C:\Users\LENOVO\miniconda3\envs\pymol\Scripts\pymol.exe"

SCRIPT_FOLDER = "PyMOL_Scripts"
OUTPUT_FOLDER = "Visualization"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

scripts = sorted(
    f for f in os.listdir(SCRIPT_FOLDER)
    if f.endswith(".pml")
)

print("=" * 70)
print("Generating High Resolution Images with PyMOL")
print("=" * 70)

success = 0
failed = 0

for script in scripts:

    script_path = os.path.abspath(
        os.path.join(SCRIPT_FOLDER, script)
    )

    print(f"\nRendering : {script}")

    process = subprocess.run(

        [
            PYMOL,
            "-r",
            script_path
        ],

        capture_output=True,
        text=True
    )

    if process.returncode == 0:

        print("✓ Done")
        success += 1

    else:

        print("✗ Failed")
        print(process.stderr)
        failed += 1

print("\n")
print("=" * 70)
print("Rendering Finished")
print("=" * 70)

print(f"Successful : {success}")
print(f"Failed     : {failed}")
print(f"Images are saved in : {OUTPUT_FOLDER}")