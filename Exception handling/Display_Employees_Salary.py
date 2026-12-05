import csv
amount = int(input("Enter a amount : "))

with open("employees.csv",'r') as file:
    reader = csv.DictReader(file)

    print("\nEmplyees earning more then",amount)

    for row in reader:
        if int(row["salary"]) > amount:
            print(f"Employee Name : {row['name']} | Salary : {row['salary']}")