students = []

# Calculate grade
def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 75:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 40:
        return "C"
    else:
        return "Fail"


# Add student
def add_student():
    name = input("Enter student name: ")
    roll = int(input("Enter roll number: "))

    for student in students:
        if student["roll"] == roll:
            print("Roll number already exists!")
            return

    python = int(input("Enter Python marks: "))
    dsa = int(input("Enter DSA marks: "))
    dbms = int(input("Enter DBMS marks: "))

    total = python + dsa + dbms
    percentage = total / 3
    grade = calculate_grade(percentage)

    student = {
        "name": name,
        "roll": roll,
        "python": python,
        "dsa": dsa,
        "dbms": dbms,
        "total": total,
        "percentage": percentage,
        "grade": grade
    }

    students.append(student)
    print("Student added successfully!")


# Display all students
def display_students():
    if len(students) == 0:
        print("No students available!")
        return

    for student in students:
        print("\n-----------------------")
        print("Name:", student["name"])
        print("Roll No:", student["roll"])
        print("Python:", student["python"])
        print("DSA:", student["dsa"])
        print("DBMS:", student["dbms"])
        print("Total:", student["total"])
        print("Percentage:", round(student["percentage"], 2))
        print("Grade:", student["grade"])


# Search student
def search_student():
    roll = int(input("Enter roll number to search: "))

    for student in students:
        if student["roll"] == roll:
            print("Student Found!")
            print("Name:", student["name"])
            print("Percentage:", student["percentage"])
            print("Grade:", student["grade"])
            return

    print("Student not found!")


# Update student marks
def update_student():
    roll = int(input("Enter roll number to update: "))

    for student in students:
        if student["roll"] == roll:

            student["python"] = int(input("New Python marks: "))
            student["dsa"] = int(input("New DSA marks: "))
            student["dbms"] = int(input("New DBMS marks: "))

            student["total"] = (
                student["python"] +
                student["dsa"] +
                student["dbms"]
            )

            student["percentage"] = student["total"] / 3

            student["grade"] = calculate_grade(
                student["percentage"]
            )

            print("Marks updated successfully!")
            return

    print("Student not found!")


# Delete student
def delete_student():
    roll = int(input("Enter roll number to delete: "))

    for student in students:
        if student["roll"] == roll:
            students.remove(student)
            print("Student deleted successfully!")
            return

    print("Student not found!")


# Find class topper
def find_topper():
    if len(students) == 0:
        print("No students available!")
        return

    topper = students[0]

    for student in students:
        if student["total"] > topper["total"]:
            topper = student

    print("Class Topper:", topper["name"])
    print("Total Marks:", topper["total"])
    print("Percentage:", topper["percentage"])


# Calculate class average
def class_average():
    if len(students) == 0:
        print("No students available!")
        return

    total = 0

    for student in students:
        total = total + student["percentage"]

    average = total / len(students)

    print("Class Average:", round(average, 2))


# Main menu
while True:

    print("\n===== STUDENT MANAGEMENT =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Find Topper")
    print("7. Class Average")
    print("8. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_student()

        elif choice == 2:
            display_students()

        elif choice == 3:
            search_student()

        elif choice == 4:
            update_student()

        elif choice == 5:
            delete_student()

        elif choice == 6:
            find_topper()

        elif choice == 7:
            class_average()

        elif choice == 8:
            print("Thank you!")
            break

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter a valid number!")