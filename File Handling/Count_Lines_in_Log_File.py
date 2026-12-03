import os

folder = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(folder, "log.txt")

with open(file_path, "w") as file:
    file.write("Application started\n")
    file.write("User logged in\n")
    file.write("Error occurred\n")
    file.write("Application stopped\n")

print("log.txt created successfully!")

import os

file_path = os.path.join(os.path.dirname(__file__), "log.txt")

with open(file_path, "r") as file:
    count = 0

    for line in file:
        count += 1

print("Total number of lines in log.txt:", count)