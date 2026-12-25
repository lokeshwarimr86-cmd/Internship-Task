import os
import shutil

source_folder = "source"
destination_folder = "destination"

os.makedirs(destination_folder, exist_ok=True)

for file in os.listdir(source_folder):
    if file.lower().endswith(".jpg"):
        source = os.path.join(source_folder, file)
        destination = os.path.join(destination_folder, file)

        shutil.move(source, destination)
        print("Moved:", file)

print("All JPG files moved successfully!")
