import random
def hangman():
    wordlist= ["python", "coding", "alpha", "banana", "laptop"]
    word=random.choice(wordlist) 
    guessedletters = []
    attemptsleft = 6 
    print("Time to play Hangman Game !")
    while attemptsleft > 0:
        displayword = ""
        for letter in word:
            if letter in guessedletters:
                displayword += letter + " "
            else:
                displayword += "_ "
        print("\nWord to guess: " + displayword.strip())
        print(f"Incorrect attempts remaining: {attemptsleft}")
        if "_" not in displayword:
            print(f"\n Congratulations! You guessed the word correctly: '{word}'!")
            break
        guess = input("Guess a letter: ").lower().strip()
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Please type a single alphabetical character.")
            continue
        if guess in guessedletters:
            print("You already tried that letter. Pick a different one!")
            continue
        guessedletters.append(guess)
        if guess in word:
            print(f"Correct match! '{guess}' is part of the string.")
        else:
            print(f" Missed track! '{guess}' is not in the hidden word.")
            attemptsleft -= 1 
    if attemptsleft == 0:
        print(f"\nGame Over! You used up your 6 attempts. The correct word was: '{secret_word}'.")
if __name__ == "__main__":
    hangman()
