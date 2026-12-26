print("===== STUDENT GRADE MANAGEMENT SYSTEM =====")
students = {}
def add_student():
    name = input("Enter student name: ")
    marks = []
    for i in range(1, 4):
        mark = float(input(f"Enter subject {i} marks: "))
        marks.append(mark)
    students[name] = marks
    print("Student added successfully!")
def view_students():
    if not students:
        print("No student records found.")
        return
    for name, marks in students.items():
        total = sum(marks)
        average = total / len(marks)
        if average >= 90:
            grade = "A"
        elif average >= 75:
            grade = "B"
        elif average >= 50:
            grade = "C"
        else:
            grade = "D"
        print("\nStudent:", name)
        print("Marks:", marks)
        print("Total:", total)
        print("Average:", round(average, 2))
        print("Grade:", grade)
while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice. Try again.")
