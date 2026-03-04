from database import connect_db
from operations import add_student, view_students, update_student, delete_student

connect_db()

while True:

    print("\nStudent Records CRUD Application")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        age = int(input("Enter age: "))
        course = input("Enter course: ")

        add_student(name, age, course)
        print("Student added successfully!")

    elif choice == "2":
        students = view_students()

        for student in students:
            print(student)

    elif choice == "3":
        student_id = int(input("Enter student ID: "))
        name = input("Enter new name: ")
        age = int(input("Enter new age: "))
        course = input("Enter new course: ")

        update_student(student_id, name, age, course)
        print("Student updated successfully!")

    elif choice == "4":
        student_id = int(input("Enter student ID to delete: "))

        delete_student(student_id)
        print("Student deleted successfully!")

    elif choice == "5":
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Please try again.")