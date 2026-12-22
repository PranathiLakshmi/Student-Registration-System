students = []

# Function to add students
def add_student():
    print("\n--- Add Student ---")

    name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")
    department = input("Enter department: ")
    email = input("Enter email: ")

    student = {
        "name": name,
        "roll_no": roll_no,
        "department": department,
        "email": email
    }

    students.append(student)

    print("\nStudent registered successfully!")


# Function to view students
def view_students():
    print("\n--- Registered Students ---")

    if len(students) == 0:
        print("No students registered yet.")

    else:
        for student in students:
            print("\nName:", student["name"])
            print("Roll Number:", student["roll_no"])
            print("Department:", student["department"])
            print("Email:", student["email"])


# Main menu
while True:

    print("\n===== STUDENT REGISTRATION SYSTEM =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice! Please try again.")