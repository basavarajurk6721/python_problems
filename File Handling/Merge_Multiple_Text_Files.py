import os

base_path = os.path.dirname(os.path.abspath(__file__))
folder_path = os.path.join(base_path, "text_files")

os.makedirs(folder_path, exist_ok=True)

with open(os.path.join(folder_path, "file1.txt"), "w") as file:
    file.write("Python is easy to learn.\n")
    file.write("Python is a programming language.\n")

with open(os.path.join(folder_path, "file2.txt"), "w") as file:
    file.write("File handling is important.\n")
    file.write("We can read and write files.\n")

with open(os.path.join(folder_path, "file3.txt"), "w") as file:
    file.write("Python supports multiple file operations.\n")

print("Folder and sample files created successfully!")