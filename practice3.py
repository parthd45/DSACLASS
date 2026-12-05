def read_mark(subject):
    while True:
        try:
            mark = int(input(f"Enter marks for {subject}: "))
            if 0 <= mark <= 100:
                return mark
        except ValueError:
            pass

        print("Enter a whole number from 0 to 100.")


def get_grade(average):
    if average >= 90:
        return "A"
    if average >= 75:
        return "B"
    if average >= 60:
        return "C"
    if average >= 40:
        return "D"
    return "F"


def main():
    subjects = ["Python", "ADBMS", "Maths"]
    students = []

    while True:
        name = input("\nStudent name (press Enter to finish): ").strip()
        if not name:
            break

        marks = [read_mark(subject) for subject in subjects]
        average = sum(marks) / len(marks)
        students.append({"name": name, "average": average})

    if not students:
        print("No student records entered.")
        return

    students.sort(key=lambda student: student["average"], reverse=True)

    print(f"\n{'Rank':<6}{'Student':<20}{'Average':>8}{'Grade':>8}")
    print("-" * 42)

    rank = 0
    previous_average = None

    for position, student in enumerate(students, start=1):
        average = student["average"]
        if average != previous_average:
            rank = position

        print(f"{rank:<6}{student['name']:<20}{average:>8.2f}{get_grade(average):>8}")
        previous_average = average


if __name__ == "__main__":
    main()