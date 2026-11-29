students = [
    ("Rahul", 85),
    ("Arun", 70),
    ("Kiran", 95),
    ("Basavaraj", 80),
    ("Ravi", 60)
]
result = sorted(students,key=lambda x:x[1])
print(f"original list is : {students}")
print(f"sorted list is : {result}")