def calculate_salary(basic,hra,da,deducation):
    gross_salary = basic + hra + da
    net_salary = gross_salary - deducation
    return gross_salary,net_salary