# compute picks a random number; keep guessing until you get it.
import random

number = random.randint(1,10)
guess = int(input("Guess a number between 1 and 10: "))

while True:
    if guess == number:
        print("you guessed correct!")
        break
    else:
        guess = int(input("wrong, guess again: "))