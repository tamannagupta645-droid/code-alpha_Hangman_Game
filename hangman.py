import random

# List of five words
words = ["apple", "python", "school", "coding", "computer"]

# Start game
print("================================")
print("       HANGMAN GAME")
print("================================")

play_again = "yes"

while play_again == "yes":

    # Select a random word
    secret_word = random.choice(words)

    guessed_letters = []
    wrong_attempts = 0
    max_attempts = 6

    print("\nGuess the hidden word!")
    print("You have 6 chances.")

    while wrong_attempts < max_attempts:

        display_word = ""

        # Display the word
        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("\nWord:", display_word)
        print("Wrong attempts:", wrong_attempts)
        print("Remaining attempts:", max_attempts - wrong_attempts)

        # Check winning condition
        if all(letter in guessed_letters for letter in secret_word):
            print("\nCongratulations! You won!")
            break

        # Take user input
        guess = input("\nGuess a letter: ").lower()

        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet.")
            continue

        # Check repeated letter
        if guess in guessed_letters:
            print("You already guessed this letter!")
            continue

        guessed_letters.append(guess)

        # Check correct or wrong guess
        if guess in secret_word:
            print("Correct guess!")
        else:
            print("Wrong guess!")
            wrong_attempts += 1

    # Game over condition
    if wrong_attempts == max_attempts:
        print("\nGame Over!")
        print("The correct word was:", secret_word)

    # Play again
    play_again = input("\nDo you want to play again? (yes/no): ").lower()

print("\nThank you for playing Hangman!")