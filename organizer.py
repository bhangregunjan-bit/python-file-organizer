import os
import shutil

# Folder you want to organize
path = "test_folder"

# File type folders
folders = {
    "Images": [".jpg", ".png", ".jpeg"],
    "Documents": [".pdf", ".txt", ".docx"],
    "Videos": [".mp4", ".mkv"],
}

# Create folders if they don't exist
for folder in folders:
    os.makedirs(os.path.join(path, folder), exist_ok=True)

# Scan files
for file in os.listdir(path):

    file_path = os.path.join(path, file)

    if os.path.isfile(file_path):

        for folder, extensions in folders.items():

            if file.lower().endswith(tuple(extensions)):

                shutil.move(file_path, os.path.join(path, folder, file))
                break