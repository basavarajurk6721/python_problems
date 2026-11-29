words = ["Apple", "Banana", "Orange", "Grapes", "Umbrella", "Mango", "Elephant"]
result = list(filter(lambda word:word[0].lower() in 'aeiou' ,words))

print(f"original words is : {words}")
print(f"words with vowels : {result}")