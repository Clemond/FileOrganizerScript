import os
import shutil

source_folder = "/Users/nicholasnieminen/Desktop/TestSorterFile"

file_types = {
     "bilder": [".jpg", ".jpeg", ".png", ".gif"],
    "dokument": [".pdf", ".docx", ".txt"],
    "videor": [".mp4", ".mov", ".avi"],
    "musik": [".mp3", ".wav"],
    "komprimerat": [".zip", ".rar"]
}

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
            print(f"Flyttade {filename} → {folder_name}/")
            moved = True
            break

    if not moved:
        print(f"Hittade ingen kategori för {filename}")