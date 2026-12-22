print("===== STUDENT REGISTRATION SYSTEM =====")

# Create an empty list
students = []

# Ask how many students to register
n = int(input("How many students do you want to register? "))

# Register students
for i in range(n):

    print("\nEnter details of student", i + 1)

    name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")
    department = input("Enter department: ")
    email = input("Enter email: ")

    # Store details in dictionary
    student = {
        "name": name,
        "roll_no": roll_no,
        "department": department,
        "email": email
    }

    # Add dictionary to list
    students.append(student)

print("\n===== ALL REGISTERED STUDENTS =====")

# Display all students
for student in students:

    print("\nName:", student["name"])
    print("Roll Number:", student["roll_no"])
    print("Department:", student["department"])
    print("Email:", student["email"])