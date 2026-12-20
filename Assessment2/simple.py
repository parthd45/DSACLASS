name = input("Enter student name: ")

m1 = int(input("Enter Python marks: "))
m2 = int(input("Enter DSA marks: "))
m3 = int(input("Enter DBMS marks: "))

total = m1 + m2 + m3
percentage = total / 3

print("\n--- Student Result ---")
print("Name:", name)
print("Total Marks:", total)
print("Percentage:", percentage)

if m1 < 40 or m2 < 40 or m3 < 40:
    print("Result: Fail")
elif percentage >= 75:
    print("Grade: Distinction")
elif percentage >= 60:
    print("Grade: First Class")
elif percentage >= 50:
    print("Grade: Second Class")
else:
    print("Grade: Pass")