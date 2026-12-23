"""
CodeAlpha Python Programming Internship - Task 1: Hangman Game
Goal: Simple text-based Hangman game where the player guesses a word one letter at a time.
Concepts used: random, while loop, if-else, strings, lists.
"""

import random

# Small predefined list of 5 words
WORDS = ["python", "coding", "laptop", "garden", "planet"]
MAX_INCORRECT_GUESSES = 6


def get_display_word(secret_word, guessed_letters):
    """Return the word with unguessed letters hidden as underscores."""
    display = []
    for letter in secret_word:
        if letter in guessed_letters:
            display.append(letter)
        else:
            display.append("_")
    return " ".join(display)


def play_hangman():
    """Run one round of the Hangman game."""
    secret_word = random.choice(WORDS)
    guessed_letters = []
    incorrect_guesses = 0

    print("\n=== Welcome to Hangman Game ===")
    print(f"Guess the word one letter at a time. You have {MAX_INCORRECT_GUESSES} incorrect guesses.")

    while incorrect_guesses < MAX_INCORRECT_GUESSES:
        current_display = get_display_word(secret_word, guessed_letters)
        print(f"\nWord: {current_display}")
        print(f"Incorrect guesses left: {MAX_INCORRECT_GUESSES - incorrect_guesses}")
        if guessed_letters:
            print(f"Guessed letters: {', '.join(guessed_letters)}")

        guess = input("Enter a single letter: ").strip().lower()

        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a valid single alphabet letter.")
            continue

        if guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try a different letter.")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print(f"Good guess! '{guess}' is in the word.")
        else:
            incorrect_guesses += 1
            print(f"Wrong guess! '{guess}' is not in the word.")

        # Check win condition
        if all(letter in guessed_letters for letter in secret_word):
            print(f"\nCongratulations! You guessed the word: {secret_word.upper()}")
            break
    else:
        print(f"\nGame Over! You ran out of guesses. The word was: {secret_word.upper()}")


def main():
    """Main loop to allow replaying the game."""
    while True:
        play_hangman()
        replay = input("\nDo you want to play again? (yes/no): ").strip().lower()
        if replay not in ("yes", "y"):
            print("Thanks for playing Hangman! Goodbye.")
            break


if __name__ == "__main__":
    main()
