from storage import load_students, save_students

# =====================================
# LOAD STUDENT DETAILS
# =====================================

#def load_students():
   # try:
        #with open("students.json", "r") as file:
           # return json.load(file)

   # except FileNotFoundError:
        #return []

    #except json.JSONDecodeError:
        #return []


# =====================================
# SAVE STUDENT DETAILS
# =====================================

def save_students():
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)


# Load existing students
students = load_students()
# Admin login function
def admin_login():
    print("\n" + "=" * 40)
    print("             ADMIN LOGIN")
    print("=" * 40)

    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == "admin" and password == "admin123":
        print("\nLogin successful!")
        return True

    else:
        print("\nInvalid username or password!")
        return False


if __name__ == "__main__":
    if admin_login():
        main()
    else:
        print("Access Denied!")


# =====================================
# WELCOME SCREEN
# =====================================

def welcome_screen():
    print("\n" + "=" * 45)
    print("       STUDENT REGISTRATION PORTAL")
    print("=" * 45)
    print("       Welcome to our application!")
    print("=" * 45)


# =====================================
# DISPLAY STUDENT DETAILS
# =====================================

def display_student(student):
    print("\n" + "-" * 35)
    print("STUDENT DETAILS")
    print("-" * 35)

    print("Name       :", student["name"])
    print("Roll Number:", student["roll_no"])
    print("Department :", student["department"])
    print("Email      :", student["email"])

    print("-" * 35)


# =====================================
# ADD STUDENT
# =====================================

def add_student():
    print("\n--- ADD STUDENT ---")

    name = input("Enter student name: ").strip()
    roll_no = input("Enter roll number: ").strip()
    department = input("Enter department: ").strip()
    email = input("Enter email: ").strip()

    if not name or not roll_no or not department or not email:
        print("All fields are required!")
        return

    for student in students:
        if student["roll_no"] == roll_no:
            print("Roll number already exists!")
            return

    if "@" not in email or "." not in email.split("@")[-1]:
        print("Please enter a valid email!")
        return

    student = {
        "name": name,
        "roll_no": roll_no,
        "department": department,
        "email": email
    }

    students.append(student)
    save_students()

    print("\nStudent registered successfully!")


# =====================================
# VIEW ALL STUDENTS
# =====================================

def view_students():
    print("\n--- ALL REGISTERED STUDENTS ---")

    if len(students) == 0:
        print("No students registered yet.")

    else:
        print("Total Students:", len(students))

        for student in students:
            display_student(student)


# =====================================
# SEARCH STUDENT
# =====================================

def search_student():
    print("\n--- SEARCH STUDENT ---")

    search_roll = input("Enter roll number to search: ")
    found = False

    for student in students:
        if student["roll_no"] == search_roll:
            print("\nStudent Found!")
            display_student(student)
            found = True
            break

    if not found:
        print("Student not found!")


# =====================================
# DELETE STUDENT
# =====================================

def delete_student():
    print("\n--- DELETE STUDENT ---")

    delete_roll = input("Enter roll number to delete: ")
    found = False

    for student in students:
        if student["roll_no"] == delete_roll:
            students.remove(student)
            save_students()

            print("Student deleted successfully!")
            found = True
            break

    if not found:
        print("Student not found!")


# =====================================
# UPDATE STUDENT
# =====================================

def update_student():
    print("\n--- UPDATE STUDENT ---")

    update_roll = input("Enter roll number to update: ")
    found = False

    for student in students:
        if student["roll_no"] == update_roll:

            print("\nStudent Found!")
            display_student(student)

            print("\n1. Update Name")
            print("2. Update Department")
            print("3. Update Email")

            choice = input("Enter your choice: ")

            if choice == "1":
                new_name = input("Enter new name: ").strip()

                if not new_name:
                    print("Name cannot be empty!")
                    return

                student["name"] = new_name

            elif choice == "2":
                new_department = input("Enter new department: ").strip()

                if not new_department:
                    print("Department cannot be empty!")
                    return

                student["department"] = new_department

            elif choice == "3":
                new_email = input("Enter new email: ").strip()

                if "@" not in new_email or "." not in new_email.split("@")[-1]:
                    print("Invalid email!")
                    return

                student["email"] = new_email

            else:
                print("Invalid choice!")
                return

            save_students()
            print("\nStudent details updated successfully!")
            found = True
            break

    if not found:
        print("Student not found!")


# =====================================
# MAIN MENU
# =====================================

welcome_screen()

while True:

    print("\n" + "=" * 40)
    print("             MAIN MENU")
    print("=" * 40)

    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Update Student")
    print("6. Exit")

    print("=" * 40)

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
        print("\nThank you for using Student Registration System!")
        break

    else:
        print("Invalid choice! Please try again.")

