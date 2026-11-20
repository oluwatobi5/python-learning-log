# Number Guessing Game:
import random
number = random.randint(1, 50)

is_running = True

while is_running:
    guess = int(input("Guess the number (1-50): "))

    if guess > number:
        print("Too high")

    elif guess == number:
        print("Correct!")
        break

    else:
        print("Too Low")