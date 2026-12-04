import os 
file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),"log.txt")

longest_line = 0
line_number = 0
max_length = 0

with open(file_path, "r") as file:
    for number,line in enumerate(file,start=1):
        if len(line.strip()) > max_length:
            max_length = len(line.strip())
            longest_line = line.strip()
            line_number = number
print(f"longest line is : {longest_line}")
print(f"line number is : {line_number}")
print(f"maximum length is : {max_length}")