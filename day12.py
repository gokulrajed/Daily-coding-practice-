print("===== PYTHON QUIZ GAME =====")

score = 0

questions = [
    {
        "question": "Which language are we learning?",
        "options": ["A. Java", "B. Python", "C. C++"],
        "answer": "B"
    },
    {
        "question": "Which function displays output?",
        "options": ["A. input()", "B. print()", "C. scan()"],
        "answer": "B"
    },
    {
        "question": "Which symbol is used for comments?",
        "options": ["A. #", "B. @", "C. $"],
        "answer": "A"
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["A. String", "B. Integer", "C. Boolean"],
        "answer": "C"
    },
    {
        "question": "Which keyword creates a loop?",
        "options": ["A. for", "B. show", "C. output"],
        "answer": "A"
    }
]

for q in questions:
    print("\n" + q["question"])

    for option in q["options"]:
        print(option)

    answer = input("Enter your answer (A/B/C): ").upper()

    if answer == q["answer"]:
        print("Correct answer!")
        score += 1
    else:
        print("Wrong answer!")

print("\n===== QUIZ RESULT =====")
print("Your score:", score, "/", len(questions))

percentage = (score / len(questions)) * 100
print("Percentage:", percentage, "%")

if score == 5:
    print("Excellent! Perfect score!")
elif score >= 3:
    print("Good job! Keep practising!")
else:
    print("Keep learning and try again!")
