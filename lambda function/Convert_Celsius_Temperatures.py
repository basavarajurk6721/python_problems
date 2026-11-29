celsius = [0,10,20,30,40,50]
fahrenheit = list(map(lambda temp:(temp * 9/5) +32 ,celsius))

print("Celsius temperatures:", celsius)
print("Fahrenheit temperatures:", fahrenheit)