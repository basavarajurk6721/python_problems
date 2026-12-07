def search_student(students, student_id):

    for student in students:
        if student["id"] == student_id:
            print("\nStudent Found!")
            print("Student ID:", student["id"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Course:", student["course"])
            return

    print("Student not found!")