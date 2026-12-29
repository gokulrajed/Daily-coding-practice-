print("===== STUDENT MANAGEMENT USING OOP =====")
class Student:
    def __init__(self, name, roll_number, department):
        self.name = name
        self.roll_number = roll_number
        self.department = department
    def display_details(self):
        print("\n===== STUDENT DETAILS =====")
        print("Name:", self.name)
        print("Roll Number:", self.roll_number)
        print("Department:", self.department)
    def introduce(self):
        print("Hello! My name is", self.name)
        print("I am studying", self.department)
student1 = Student("Arun", 101, "AI & Data Science")
student2 = Student("Priya", 102, "Computer Science")
student1.display_details()
student1.introduce()
student2.display_details()
student2.introduce()
print("\n===== OOP PROGRAM COMPLETED =====")
