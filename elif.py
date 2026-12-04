students = {}

while True:
    print("\n--- Student Marks Manager ---")
    print("1. Add or update a student")
    print("2. Show all students")
    print("3. Calculate class average")
    print("4. Show top scorers")
    print("5. Exit")

    choice = input("Choose an option: ").strip()

    if choice == "1":
        name = input("Enter student name: ").strip()

        if not name:
            print("Please enter a name.")
            continue

        try:
            marks = int(input("Enter marks (0–100): "))
        except ValueError:
            print("Please enter a whole number.")
            continue

        if 0 <= marks <= 100:
            students[name] = marks
            print(f"Saved marks for {name}.")
        else:
            print("Marks must be between 0 and 100.")

    elif choice == "2":
        if not students:
            print("No students added yet.")
            continue

        print("\nStudent marks")
        for name, marks in sorted(students.items()):
            print(f"{name}: {marks}/100")

    elif choice == "3":
        if not students:
            print("No marks to calculate.")
            continue

        average = sum(students.values()) / len(students)
        print(f"Class average: {average:.2f}/100")

    elif choice == "4":
        if not students:
            print("No students added yet.")
            continue

        highest = max(students.values())
        top_scorers = [name for name, marks in students.items() if marks == highest]
        print(f"Top scorers: {', '.join(top_scorers)} ({highest}/100)")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Please choose a number from 1 to 5.")