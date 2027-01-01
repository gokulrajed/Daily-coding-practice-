import re
print("===== PYTHON REGULAR EXPRESSIONS =====")
text = """
My name is Arun.
I am learning Python in 2027.
My student ID is 12345.
My email is arun@example.com.
My contact number is 9876543210.
"""
print("\n===== SEARCH WORD =====")
result = re.search("Python", text)
if result:
    print("Python found in the text!")
else:
    print("Python not found.")
print("\n===== FIND NUMBERS =====")
numbers = re.findall(r"\d+", text)
print("Numbers found:", numbers)
print("\n===== FIND EMAIL =====")
emails = re.findall(
    r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
    text
)
print("Email addresses:", emails)
print("\n===== REPLACE WORD =====")
updated_text = re.sub("Arun", "Student", text)
print(updated_text)
print("\n===== DIGIT VALIDATION =====")
value = "12345"
if re.fullmatch(r"\d+", value):
    print("Valid number!")
else:
    print("Invalid number!")
print("\n===== REGEX PRACTICE COMPLETED =====")
