#!/usr/bin/env python3

import os
import shutil

source_folder = os.getcwd()

file_types = {
    "pictures": [".jpg", ".jpeg", ".png", ".gif"],
    "documents": [".pdf", ".docx", ".txt"],
    "videos": [".mp4", ".mov", ".avi"],
    "music": [".mp3", ".wav"],
    "compromised": [".zip", ".rar"]
}

print(f"Organizing files in: {source_folder}")


for filename in os.listdir(source_folder):
    file_path = os.path.join(source_folder, filename)
    
    if os.path.isdir(file_path):
        continue
    
    _, extension = os.path.splitext(filename)
    extension = extension.lower()

    moved = False
    for folder_name, extensions in file_types.items():
        if extension in extensions:
            target_folder = os.path.join(source_folder, folder_name)
            os.makedirs(target_folder, exist_ok=True)
            shutil.move(file_path, target_folder)
            print(f"Moved {filename} → {folder_name}/")
            moved = True
            break

    if not moved:
        print(f"Found no category for {filename}")