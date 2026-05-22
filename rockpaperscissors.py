
import random

# List of possible choices
choices = ["rock", "paper", "scissors"]

print("=== Rock, Paper, Scissors Game ===")

# Loop to allow multiple rounds
while True:
    # User input
    user_choice = input("Enter your choice (rock/paper/scissors): ").lower()

    # Validate user input
    if user_choice not in choices:
        print("Invalid choice! Please choose rock, paper, or scissors.\n")
        continue

    # Computer randomly chooses
    computer_choice = random.choice(choices)

    # Display choices
    print(f"Computer chose: {computer_choice}")

    # Determine winner
    if user_choice == computer_choice:
        print("It's a tie!")

    elif (
        (user_choice == "rock" and computer_choice == "scissors") or
        (user_choice == "scissors" and computer_choice == "paper") or
        (user_choice == "paper" and computer_choice == "rock")
    ):
        print("You win!")

    else:
        print("Computer wins!")

    # Ask to play again
    play_again = input("\nDo you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("Thanks for playing!")
        break

    print()  