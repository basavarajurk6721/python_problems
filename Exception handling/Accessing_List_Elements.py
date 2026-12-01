numbers = [10, 20, 30, 40, 50]
try:
    index = int(input("Enter the index of the element you want to access: "))
    value = numbers[index]
    print(f"The value at index {index} is: {value}")
except ValueError:
    print("Error: Invalid input. Please enter a numeric value.")
except IndexError:
    print("Error: Index out of range. Please enter a valid index.")