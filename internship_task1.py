import random

def hangman():
    # Step 1: Predefined list of words
    words = ["python", "hangman", "random", "string", "lists"]
    word = random.choice(words)  # Pick a random word
    guessed_word = ["_"] * len(word)  # Hidden word with underscores
    attempts = 6  # Maximum incorrect guesses
    guessed_letters = []  # Track guessed letters

    print("Welcome to Hangman!")
    print("Guess the word: ", " ".join(guessed_word))
    
    # Step 2: Main game loop
    while attempts > 0 and "_" in guessed_word:
        guess = input("Guess a letter: ").lower()
        
        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.")
            continue
        if guess in guessed_letters:
            print("You already guessed that letter. Try again.")
            continue
        
        guessed_letters.append(guess)
        
        # Step 3: Check guess
        if guess in word:
            print(f"Good job! '{guess}' is in the word.")
            for i in range(len(word)):
                if word[i] == guess:
                    guessed_word[i] = guess
        else:
            attempts -= 1
            print(f"Wrong guess! You have {attempts} attempts left.")
        
        print("Word: ", " ".join(guessed_word))
    
    # Step 4: End game result
    if "_" not in guessed_word:
        print("🎉 Congratulations! You guessed the word:", word)
    else:
        print("❌ Out of attempts! The word was:", word)


# Run the game
hangman()
