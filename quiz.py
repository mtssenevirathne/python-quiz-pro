
questions = [
    {
        "question": "What is the correct file extension for Python files?",
        "options": ["A. .pt", "B. .py", "C. .python", "D. .p"],
        "answer": "B"
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["A. function", "B. define", "C. def", "D. fun"],
        "answer": "C"
    },
    {
        "question": "Which data type stores True or False?",
        "options": ["A. String", "B. Integer", "C. List", "D. Boolean"],
        "answer": "D"
    },
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["A. //", "B. #", "C. <!--", "D. **"],
        "answer": "B"
    },
    {
        "question": "Which function displays output in Python?",
        "options": ["A. show()", "B. display()", "C. print()", "D. output()"],
        "answer": "C"
    }
]

score = 0

print("================================")
print("       PYTHON QUIZ APP")
print("================================")

for number, question in enumerate(questions, start=1):
    print(f"\nQuestion {number}: {question['question']}")

    for option in question["options"]:
        print(option)

    answer = input("Enter your answer (A/B/C/D): ").strip().upper()

    if answer == question["answer"]:
        print("Correct! 🎉")
        score += 1
    else:
        print(f"Incorrect! Correct answer: {question['answer']}")

print("\n================================")
print("           QUIZ RESULT")
print("================================")

print(f"Your score: {score}/{len(questions)}")
print(f"Percentage: {(score / len(questions)) * 100:.1f}%")

if score == len(questions):
    print("Excellent! Perfect score! 🏆")
elif score >= 3:
    print("Good job! Keep learning! 👏")
else:
    print("Keep practising! You can do it! 💪")

print("================================")
