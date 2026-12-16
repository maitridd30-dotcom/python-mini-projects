
import random

number = random.randint(1, 10)

print("===== NUMBER GUESSING GAME =====")
print("Guess a number between 1 and 10")

while True:
    guess = int(input("Enter your guess: "))

    if guess == number:
        print("Congratulations! Correct guess.")
        break

    elif guess < number:
        print("Too low! Try again.")

    else:
        print("Too high! Try again.")
      
