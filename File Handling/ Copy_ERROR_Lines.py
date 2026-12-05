import os
base_path = os.path.dirname(os.path.abspath(__file__))

input_path = os.path.join(base_path,"log.txt")
output_path = os.path.join(base_path,"error_log.txt")

with open(input_path,'r') as source:
    with open(output_path,'w') as destination:
        for line in source:
            if "ERROR" in line.upper():
                destination.write(line)
print("Error lines copied successfully!")