import random

number = random.randint(1, 100)
attempts = 0

while True:
    guess = input("Guess a number 1-100: ")
    if not guess.isdigit():
        print("Enter a number")
        continue
    guess = int (guess)
    attempts += 1
    if guess < number:
        print("Higher")
    elif guess > number:
        print("Lower")
    else:
        print("Correct in", attempts,"attempts")
        break