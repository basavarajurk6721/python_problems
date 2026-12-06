def is_prime(num):
    if num <= 1:
        return False

    for i in range(2,num):
        if num % i == 0:
            return False
    return True
def factorial(num):
    if num < 0:
        return "factorial is not defined for negative numbers"

    fact = 1
    for i in range(1,num+1):
        fact *= i

    return fact

def is_armstong(num):
    temp = num
    digits = len(str(num))
    total = 0

    while temp < 0:
        digit = temp % 10
        total = digit ** digits
        temp //= 10 

    return total == num