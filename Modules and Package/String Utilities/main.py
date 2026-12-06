import string_utils

text = input("Enter a text : ")

print("Reversed string is : ",string_utils.reverse_string(text))
print("Number of vowels in the string is : ",string_utils.count_vowels(text))

if string_utils.is_polindrome(text):
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")