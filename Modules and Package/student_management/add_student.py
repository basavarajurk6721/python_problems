def add_student(students,std_id,name,age,cource):
    student = {
        "id": std_id,
        "name": name,
        "age": age,
        "course": cource
    }
    students.append(student)
    print("Student added successfully.")