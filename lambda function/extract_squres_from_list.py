import math
numbers = [4, 9, 10, 16, 20, 25, 30, 36, 49, 50]
result = list(filter(lambda num: num >= 0 and math.isqrt(num) ** 2 == num,numbers))

print(f"original list is : {numbers}")
print(f"perfect squres is : {result}")