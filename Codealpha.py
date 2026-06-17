import random
words = ["python", "apple", "school", "computer", "garden"]
word = random.choice(words)
guessed_word = ["_"] * len(word)
guessed_letters = []
incorrect_guesses = 0
max_incorrect = 6

print(" Welcome to Hangman Game!")
print("Guess the word one letter at a time.")

while incorrect_guesses < max_incorrect and "_" in guessed_word:
    print("\nWord:", " ".join(guessed_word))
    print("Incorrect guesses left:", max_incorrect - incorrect_guesses)
    guess = input("Enter a letter: ").lower()
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print(" Correct Guess!")

        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess
    else:
        print("Wrong Guess!")
        incorrect_guesses += 1
if "_" not in guessed_word:
    print("\n Congratulations! You guessed the word:", word)
else:
    print("\nGame Over!")
    print("The correct word was:", word)
