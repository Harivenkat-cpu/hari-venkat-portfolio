
# Student Attendance Tracker

students = []

n = int(input("Enter number of students: "))

for i in range(n):
    name = input("Enter student name: ")
    status = input("Enter attendance (P/A): ").upper()

    students.append((name, status))

present = 0
absent = 0

for name, status in students:
    if status == "P":
        present += 1
    elif status == "A":
        absent += 1

print("\n--- Attendance Report ---")

for name, status in students:
    if status == "P":
        print(name, "- Present")
    elif status == "A":
        print(name, "- Absent")

print("Total Present:", present)
print("Total Absent:", absent)
