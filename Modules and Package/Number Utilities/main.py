import number_utils

num = int(input("Enter a number : "))

if number_utils.is_prime(num):
    print("prime number")
else:
    print("not a prime number")

print("factorial",number_utils.factorial(num))

if number_utils.is_armstong(num):
    print("armstrong number")
else:
    print("not an armstong number")