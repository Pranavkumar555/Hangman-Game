
import random

# Step 1: Create a list of 5 words
words = ["apple", "tiger", "python", "mango", "school"]

word = random.choice(words)

guessed = []
attempts = 6

print("==============================")
print("     WELCOME TO HANGMAN")
print("==============================")

while attempts > 0:

    display = ""

    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)
    print("Attempts remaining:", attempts)

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet!")
        continue

    if guess in guessed:
        print("You already guessed this letter!")
        continue

    guessed.append(guess)

    if guess in word:
        print("Correct guess!")
    else:
        attempts -= 1
        print("Wrong guess!")

    if all(letter in guessed for letter in word):
        print("\n==============================")
        print("     CONGRATULATIONS!")
        print("         YOU WIN!")
        print("==============================")
        break

if attempts == 0:
    print("\n==============================")
    print("         GAME OVER!")
    print("The correct word was:", word)
    print("==============================")
