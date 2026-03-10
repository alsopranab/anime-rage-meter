from PIL import Image
import os

folder = "faces"

for file in os.listdir(folder):
    path = os.path.join(folder, file)

    try:
        img = Image.open(path)
        new_path = os.path.splitext(path)[0] + ".png"
        img.save(new_path, "PNG")
        print("Converted:", file)

    except Exception as e:
        print("Skipped:", file, e)