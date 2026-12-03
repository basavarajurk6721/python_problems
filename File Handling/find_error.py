import os
search_error = input("Enter the error message to search: ")
file_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "log.txt")
with open(file_path, "r") as file:
    found = False
    
    for line in file:
        if search_error.lower() in line.lower():
            print(line.strip())
            found = True

    if not found:
        print("Error message not found.")