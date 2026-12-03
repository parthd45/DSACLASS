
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


students = []

n = int(input("Enter number of students: "))

for i in range(n):
    name = input("\nEnter student name: ")
    m1 = int(input("Enter subject 1 marks: "))
    m2 = int(input("Enter subject 2 marks: "))
    m3 = int(input("Enter subject 3 marks: "))

    total = m1 + m2 + m3
    percentage = total / 3
    grade = calculate_grade(percentage)

    student = {
        "name": name,
        "total": total,
        "percentage": percentage,
        "grade": grade
    }

    students.append(student)

# Display student details
print("\n--- Student Report ---")

for s in students:
    print("\nName:", s["name"])
    print("Total:", s["total"])
    print("Percentage:", round(s["percentage"], 2))
    print("Grade:", s["grade"])

# Find topper
if students:
    topper = students[0]

    for s in students:
        if s["total"] > topper["total"]:
            topper = s

    print("\nTopper:", topper["name"])
    print("Highest Marks:", topper["total"])
