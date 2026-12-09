#                          Simple Quiz App

name = input("Enter your name: ")
project_name = "Calculator"

print("Hello",name,"Welcome to",project_name.title())


# qs (using dictionaries)
questions = [
    {
        "question": "In Python, single-line comments are added using ?",
        "options": ["#", "@", "*", "//"],
        "answer": 1,
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["func", "define", "def", "function"],
        "answer": 3,
    },
    {
        "question": "What OOP stands for",
        "options": ["Operational-Oriented Programming", "Object-Oriented Programming", "none", "Open-Source Operating Program"],
        "answer": 2,
    },
    {
        "question": "Which data type is used to store True or False?",
        "options": ["int", "str", "float", "bool"],
        "answer": 4,
    },
    {
        "question": "How many basic pillar of OOP are?",
        "options": ["8", "4", "2", "5"],
        "answer": 2,
    },
]


# asking for answers
def get_choice(total_options):
    # Keep asking until the user enters a valid option number
    while True:
        try:
            choice = int(input("Your answer (number): "))
            if 1 <= choice <= total_options:
                return choice
            print("Please choose a number from the list.")
        except ValueError:
            print("Please enter a number.")


def ask_question(number, q):
    print(f"\nQ{number}. {q['question']}")
    position = 1
    for option in q["options"]:
        print(f"  {position}. {option}")
        position += 1

    choice = get_choice(len(q["options"]))

    if choice == q["answer"]:
        print("Correct!")
        return 1
    else:
        correct_text = q["options"][q["answer"] - 1]
        print(f"Wrong! The correct answer is: {correct_text}")
        return 0


def get_feedback(percentage):
    if percentage == 100:
        return "Excellent!"
    if percentage >= 50:
        return "Good job!"
    return "Need to practice more!"

def show_result(score, total):
    percentage = score / total * 100
    print("\n RESULT ")
    print(f"Score: {score}/{total}")
    print(f"Percentage: {percentage:.0f}%")
    print(get_feedback(percentage))


def play_quiz():
    score = 0
    number = 1
    for q in questions:
        score += ask_question(number, q)
        number += 1
    show_result(score, len(questions))


while True:
    play_quiz()
    again = input("\nPlay again? (yes/no): ").lower()
    if again != "yes":
        print(f"Thanks for playing, {name}!")
        break