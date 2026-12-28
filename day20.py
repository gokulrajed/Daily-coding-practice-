print("===== PYTHON FILE HANDLING =====")
filename = "my_notes.txt"
with open(filename, "w") as file:
    file.write("Welcome to my Python journey!\n")
    file.write("Today is Day 20 of my coding challenge.\n")
    file.write("I am learning Python File Handling.\n")
print("\nFile created and data written successfully!")
print("\n===== READING FILE =====")
with open(filename, "r") as file:
    content = file.read()
    print(content)
with open(filename, "a") as file:
    file.write("I am improving my programming skills every day!\n")
print("New data added successfully!")
print("\n===== UPDATED FILE CONTENT =====")
with open(filename, "r") as file:
    print(file.read())
print("===== FILE HANDLING COMPLETED =====")
