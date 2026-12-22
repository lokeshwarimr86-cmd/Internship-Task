import random

words = ["apple", "mango", "peach", "grape", "berry"]
word = random.choice(words)

display = ["_"] * len(word)
wrong = 0
limit = 6

print("Welcome to Hangman Game!")

while wrong < limit and "_" in display:
    print("\nWord:", " ".join(display))
    guess = input("Enter a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Enter a single alphabet!")
        continue

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
        print("Good guess!")
    else:
        wrong += 1
        print("Wrong guess!", wrong, "/", limit)

if "_" not in display:
    print("You guessed it! The word was:", word)
else:
    print("Game Over! The word was:", word)
