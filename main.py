import json

# Load student details from JSON file
def load_students():
    try:
        with open("students.json", "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        return []


# Save student details into JSON file
def save_students():
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)


# Load existing students
students = load_students()


# Function to add students
# Function to add students
def add_student():
    print("\n--- Add Student ---")

    name = input("Enter student name: ").strip()
    roll_no = input("Enter roll number: ").strip()
    department = input("Enter department: ").strip()
    email = input("Enter email: ").strip()

    # Check empty details
    if not name or not roll_no or not department or not email:
        print("All fields are required!")
        return

    # Check duplicate roll number
    for student in students:
        if student["roll_no"] == roll_no:
            print("Roll number already exists!")
            return

    # Check email format
    if "@" not in email or "." not in email.split("@")[-1]:
        print("Please enter a valid email!")
        return

    # Create student dictionary
    student = {
        "name": name,
        "roll_no": roll_no,
        "department": department,
        "email": email
    }

    students.append(student)
    save_students()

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


# Function to search student
def search_student():
    print("\n--- Search Student ---")

    search_roll = input("Enter roll number to search: ")
    found = False

    for student in students:
        if student["roll_no"] == search_roll:
            print("\nStudent Found!")
            print("Name:", student["name"])
            print("Roll Number:", student["roll_no"])
            print("Department:", student["department"])
            print("Email:", student["email"])
            found = True
            break

    if found == False:
        print("Student not found!")


# Function to delete student
def delete_student():
    print("\n--- Delete Student ---")

    delete_roll = input("Enter roll number to delete: ")
    found = False

    for student in students:
        if student["roll_no"] == delete_roll:
            students.remove(student)
            save_students()
            print("\nStudent deleted successfully!")
            found = True
            break

    if found == False:
        print("Student not found!")


# Function to update student
def update_student():
    print("\n--- Update Student ---")

    update_roll = input("Enter roll number to update: ")
    found = False

    for student in students:
        if student["roll_no"] == update_roll:

            print("\nStudent Found!")
            print("1. Update Name")
            print("2. Update Department")
            print("3. Update Email")

            choice = input("Enter your choice: ")

            if choice == "1":
                student["name"] = input("Enter new name: ")

            elif choice == "2":
                student["department"] = input("Enter new department: ")

            elif choice == "3":
                student["email"] = input("Enter new email: ")

            else:
                print("Invalid choice!")
                return

            save_students()
            print("Student details updated successfully!")

            found = True
            break

    if found == False:
        print("Student not found!")


# Main menu
while True:
    print("\n===== STUDENT REGISTRATION SYSTEM =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Update Student")
    print("6. Exit")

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
        update_student()

    elif choice == "6":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice! Please try again.")