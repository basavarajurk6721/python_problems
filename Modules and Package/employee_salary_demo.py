import employee_salary

basic = float(input("Enter the basic salary: "))
hra = float(input("Enter the HRA: "))
da = float(input("Enter the DA: "))
deduction = float(input("Enter the deduction: "))

gross_salary, net_salary = employee_salary.calculate_salary(basic, hra, da, deduction)
print("\nEmployee salary details : ")

print("basic : ",basic)
print("hra : ",hra)
print("da : ",da)
print("deduction : ",deduction)

print("gross salary : ",gross_salary)
print("net salary : ",net_salary)