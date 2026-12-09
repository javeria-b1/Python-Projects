#                           number guessing game

name = input("Enter your name: ")
project_name = "Number Guessing Game"

print("Hello",name,"Welcome to",project_name.title())
print("Guess a number between 1 and 50")


secret_number = 5    # as per choice
guesses = []
attempts = 3

# attempts
while len(guesses) <3:
    guess = int(input("Enter your guess: "))
    guesses.append(guess)      # player attempts

    if guess == secret_number:      # if chooses real secret number
        print("Congratulations! You Won")
        break

    elif guess < secret_number:
        print("Too Low!")

    else:
        print("Too High!")


    attempts_left = 3-len(guesses)      # to show no.of attempts player has after every attempt
    print("Attempts left:",attempts_left)

else:
    print("Game Over!")
    print("Correct number was", secret_number)

print("Your Guesses", guesses)      # to print all guesses that played made
print("Secret number was",secret_number)



 
    



