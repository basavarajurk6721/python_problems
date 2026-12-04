import os
file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),"log.txt")

error_count = 0
worning_count = 0
info_count = 0

with open(file_path, "r") as file:
    for line in file:
        if "ERROR" in line.upper():
            error_count += 1
        elif "WARNING" in line.upper():
            worning_count += 1
        elif "INFO" in line.upper():
            info_count += 1

print(f"error count is : {error_count}")
print(f"worning count is : {worning_count}")
print(f"total info count is : {info_count}")