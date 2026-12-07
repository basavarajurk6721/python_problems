def display_students(students):

    if len(students) == 0:
        print("No student records found.")
        return

    print("\nStudent Details")

    for student in students:
        print("----------------------")
        print("Student ID:", student["id"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Course:", student["course"])