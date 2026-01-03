"""
January 2026.
Author: Jayesh Sharma.
Program: Number Guessing Game.
"""
import random
import sys


def get_valid_int(prompt: str) -> int:
    """
    Prompts the user for an integer and handles invalid input.

    Args:
        prompt (str): The text to display to the user.

    Returns:
        int: The valid integer entered by the user.
    """
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def play_round() -> None:
    """
    Executes a single round of the game, including range setup
    and the guessing loop.
    """
    print("\n--- New Round ---")
    low = get_valid_int("Enter lower limit: ")
    high = get_valid_int("Enter upper limit: ")

    if low >= high:
        print("Error: Lower limit must be less than upper limit.")
        return

    target = random.randint(low, high)
    attempts = 0

    while True:
        guess = get_valid_int(f"Guess a number between {low} and {high}: ")
        attempts += 1

        if guess == target:
            print(f"Correct! Found in {attempts} attempts.")
            break
        elif guess < target:
            print("Too low!")
        else:
            print("Too high!")


def main() -> None:
    """
    The main entry point of the script. Handles the welcome message
    and the game's replay logic.
    """
    print("Welcome to Guess the Number!")
    while True:
        play_round()
        if input("Play again? (y/n): ").lower() != 'y':
            print("Goodbye.")
            sys.exit()


if __name__ == "__main__":
    main()