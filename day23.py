print("===== PYTHON MODULES AND PACKAGES =====")
import math
number = 25
print("\n===== MATH MODULE =====")
print("Square root:", math.sqrt(number))
print("Power:", math.pow(5, 2))
print("Factorial:", math.factorial(5))
import random
print("\n===== RANDOM MODULE =====")
print("Random number:", random.randint(1, 100))
colors = ["Red", "Blue", "Green", "Purple"]
print("Random color:", random.choice(colors))
import datetime
print("\n===== DATETIME MODULE =====")
current_date = datetime.date.today()
print("Today's date:", current_date)
current_time = datetime.datetime.now().strftime("%H:%M:%S")
print("Current time:", current_time)
def greet(name):
    return "Hello, " + name + "! Welcome to Python modules."
print("\n===== CUSTOM FUNCTION =====")
print(greet("Python Learner"))
print("\n===== MODULES PRACTICE COMPLETED =====")
