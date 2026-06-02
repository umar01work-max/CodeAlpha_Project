import random

words = ["python", "hangman", "computer", "programming", "keyboard"]

word = random.choice(words)

guessed_letters = []
incorrect_guesses = 0
max_incorrect = 6
display = ["_"] * len(word)

print("Welcome to Hangman!")
print("Guess the word one letter at a time.")
print("You have 6 incorrect guesses allowed.")

while incorrect_guesses < max_incorrect and "_" in display:
    print("\nCurrent word: " + " ".join(display))
    print(f"Incorrect guesses: {incorrect_guesses}/{max_incorrect}")
    print("Guessed letters: " + ", ".join(sorted(guessed_letters)))

    guess = input("Enter a letter: ").strip().lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
        print("Good guess!")
    else:
        incorrect_guesses += 1
        print("Wrong guess!")

if "_" not in display:
    print("\nCongratulations! You guessed the word: " + word)
else:
    print("\nGame over! The word was: " + word)