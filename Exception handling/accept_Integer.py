try:
    number = int(input("Enter the number : "))
    print(f"you entered : {number}")
except ValueError:
    print(f"error:pleace enter a valid integer.")