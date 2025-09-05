import random

#Predefined list of words
words = ["apple" , "tiger" , "chair" , "house" , "water"]

#Randomly choose a word
word = random.choice(words)
guessed_word = ["_"] * len(word)
attempts_left = 6
guessed_letters = []


print("=== Welcome to Hangman ===")
print("You have 6 incorrect guesses.")
print("Word:" , " " .join(guessed_word))

while attempts_left > 0 and "_" in guessed_word:
    guess = input("\nGuess a letter: ").lower()

    #Input validation
    if len(guess) != 1 or not guess.isalpha():
        print("Invalid input! Please enter single letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct guess!")
        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess
    else:
        attempts_left -= 1
        print("Wrong guess! Attempts left:" , attempts_left)

    print("Word:" , " ".join(guessed_word))
    print("Guessed letters:" , " , ".join(guessed_letters))

# Game result
if "_" not in guessed_word:
    print("\congratulations! You guessed the word:" , word)
else:
    print("\nGame Over! The word was:" , word)
    
    
