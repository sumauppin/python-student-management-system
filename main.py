def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    course = input("Enter course: ")

    with open("students.txt", "a") as file:
        file.write(f"{name},{roll},{course}\n")

    print("Student added successfully")


def view_students():

    try:
        with open("students.txt", "r") as file:

            students = file.readlines()

            if not students:
                print("No student records found")
                return

            print("\nStudent Records:\n")

            for student in students:
                name, roll, course = student.strip().split(",")

                print(f"Name: {name}")
                print(f"Roll No: {roll}")
                print(f"Course: {course}")
                print("-------------------")

    except FileNotFoundError:
        print("No records found")


def search_student():

    roll_number = input("Enter roll number to search: ")

    found = False

    with open("students.txt", "r") as file:

        for student in file:

            name, roll, course = student.strip().split(",")

            if roll == roll_number:

                print("\nStudent Found")
                print(f"Name: {name}")
                print(f"Roll No: {roll}")
                print(f"Course: {course}")

                found = True
                break

    if not found:
        print("Student not found")


def delete_student():

    roll_number = input("Enter roll number to delete: ")

    students = []

    found = False

    with open("students.txt", "r") as file:

        students = file.readlines()

    with open("students.txt", "w") as file:

        for student in students:

            name, roll, course = student.strip().split(",")

            if roll != roll_number:
                file.write(student)

            else:
                found = True

    if found:
        print("Student deleted successfully")

    else:
        print("Student not found")


while True:

    print("\n===== Student Management System =====")

    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("Exiting program...")
        break

    else:
        print("Invalid choice")