#                         rock,paper,scissor

name = input("Enter your name: ")
project_name = "Rock, Paper, Scissor"

print("Hello",name,"Welcome to",project_name.title())


# Simple Rock Paper Scissors

import random

choices = ["rock", "paper", "scissors"]
user_score = 0
computer_score = 0

print("ROCK, PAPER, SCISSORS")

while True:
    user = input("\nEnter rock, paper or scissors: ").lower()

    if user not in choices:
        print("Invalid choice. Try again.")
        continue

    computer = random.choice(choices)
    print("Computer chose:", computer)

    if user == computer:
        print("It's a tie!")
    elif user == "rock" and computer == "scissors":
        print("You win!")
        user_score += 1
    elif user == "paper" and computer == "rock":
        print("You win!")
        user_score += 1
    elif user == "scissors" and computer == "paper":
        print("You win!")
        user_score += 1
    else:
        print("Computer wins!")
        computer_score += 1

    print(f"Score -> You: {user_score} | Computer: {computer_score}")

    again = input("\nDo you want to play again? (yes/no): ").lower()
    if again != "yes":
        print("Goodbye!")
        break


    # asking if want to play again
    again = input("\nDo you want to play again? (yes/no): ").lower()
    if again != "yes":
        print("Goodbye!")
        break