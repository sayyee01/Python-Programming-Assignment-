import random

# Generate a random number between 1 and 100
secret_number = random.randint(1, 100)

# Variable to count attempts
attempts = 0

print("=== Number Guessing Game ===")

while True:
    # User enters a guess
    guess = int(input("Guess a number between 1 and 100: "))

    # Increase attempt count
    attempts += 1

    # Check the guess
    if guess < secret_number:
        print("Too low! Guess again.")

    elif guess > secret_number:
        print("Too high! Guess again.")

    else:
        print(f"Correct! You guessed the number in {attempts} attempts.")
        break