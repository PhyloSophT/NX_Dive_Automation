import os
import shutil
import zipfile

"""
Put the downloaded zip-files in the same folder as this script.
Adjust the root directory to the parent folder of the script/zip folders to extract.
Should be able to extract multiple fluids as well, did not test yet.
"""

# -------------------- #
# -- Configure this -- #
# -------------------- #
root_dir = r"C:\Users\adr61871\Desktop\fisherman_test\sim_data\mine" # root directory

dest_dir_name = "merged" # name of directory where files will be extracted, can be chosen freely

# ------------------------ #
# -- don't change below -- #
# ------------------------ #
fluids_target = os.path.join(root_dir, dest_dir_name, "fluids")
walls_target = os.path.join(root_dir, dest_dir_name, "walls")

destination = os.path.join(root_dir, dest_dir_name)

os.makedirs(fluids_target, exist_ok=True)
os.makedirs(walls_target, exist_ok=True)

def copy_fluids(root_dir=root_dir, remove_0=True):
    print("Scanning folders...")

    for dir in os.listdir(root_dir):
        path = os.path.join(root_dir, dir)
        if not os.path.isdir(path):
            continue

        fluids_path = os.path.join(path, "Fluids")

        if not os.path.isdir(fluids_path):
            print(f"No Fluids folder in {path}")
            continue

        for fluid_dir in os.listdir(fluids_path):
            subfolder_path = os.path.join(fluids_path, fluid_dir)
            if not os.path.isdir(subfolder_path):
                continue

            expected_file = f"{fluid_dir}_0.vtp"
            file_path = os.path.join(subfolder_path, expected_file)

            if os.path.isfile(file_path):
                new_file_name = expected_file.replace("_0.vtp", ".vtp") if remove_0 else expected_file
                dest_path = os.path.join(fluids_target, new_file_name)
                shutil.move(file_path, dest_path)
                print(f"Copied: {file_path} -> {dest_path}")

            else:
                print(f"Missing file: {file_path}")

def copy_walls(root_dir=root_dir):

    for dir in os.listdir(root_dir):
        path = os.path.join(root_dir, dir)
        if not os.path.isdir(path):
            continue

        walls_path = os.path.join(path, "Walls")

        if not os.path.isdir(walls_path):
            continue

        for f in os.listdir(walls_path):
            if f.endswith(".vtu"):
                src_file = os.path.join(walls_path, f)
                dest_file = os.path.join(walls_target, f)

                shutil.move(src_file, dest_file)
                print(f"Copied: {src_file} -> {dest_file}")

def unzip_dirs(root_dir=root_dir):
    for item in os.listdir(root_dir):
        if item.endswith(".zip"):
            zip_path = os.path.join(root_dir, item)
            extract_folder = os.path.join(root_dir, os.path.splitext(item)[0])
            os.makedirs(extract_folder, exist_ok=True)

            print(f"Unzipping {zip_path} into {extract_folder}...")

            try:
                with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                    zip_ref.extractall(extract_folder)
                print(f"Unzipped {item} successfully.")
            except zipfile.BadZipFile:
                print(f"Error: {zip_path} is not a valid zip file.")

if __name__ == "__main__":
    unzip_dirs()
    copy_fluids()
    copy_walls()