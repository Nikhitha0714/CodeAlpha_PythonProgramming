import os
import shutil

source_folder = "files"
destination_folder = "images"

if not os.path.exists(source_folder):
    os.mkdir(source_folder)

if not os.path.exists(destination_folder):
    os.mkdir(destination_folder)

for file in os.listdir(source_folder):
    if file.lower().endswith(".jpg"):
        shutil.move(
            os.path.join(source_folder, file),
            os.path.join(destination_folder, file)
        )

print("JPG files moved successfully!")