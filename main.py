import os
import shutil
folder_path = "test files"


files = os.listdir(folder_path)

print("Files found in directory:")
documents = [".txt", ".pdf",".xls",".xlsx"]
images = [".png", ".jpg",".bmp"]

os.makedirs(os.path.join(folder_path, "documents"), exist_ok=True)
os.makedirs(os.path.join(folder_path, "images"), exist_ok=True)
os.makedirs(os.path.join(folder_path, "others"), exist_ok=True)
for file in files:
    if os.path.isfile(os.path.join(folder_path, file)):
         
       name, extension = os.path.splitext(file)
       print(file, "->", extension)


       if extension in documents:
          shutil.move(
            os.path.join(folder_path, file),
            os.path.join(folder_path, "Documents", file)
        )

       elif extension in images:
          shutil.move(
            os.path.join(folder_path, file),
            os.path.join(folder_path, "Images", file)
        )

       else:
          shutil.move(
            os.path.join(folder_path, file),
            os.path.join(folder_path, "Others", file)
        )    