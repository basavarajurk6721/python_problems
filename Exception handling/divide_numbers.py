def divide_numbers(a,b):
    try:
        result = a / b
        print(f"division result is : {result}")
    except ZeroDivisionError:
        print("Error: Cannot divide a number by zero.")

num1 = int(input("Enter a first number : "))
num2 = int(input("Enter a second number : "))

divide_numbers(num1,num2)