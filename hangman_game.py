import random

def play_hangman():
    # Predefined list of 5 words
    word_list = ["python", "developer", "automation", "software", "backend"]
    word = random.choice(word_list).upper()
    
    word_letters = set(word) # Letters in the word
    guessed_letters = set()  # Letters guessed by the user
    
    attempts_remaining = 6
    
    print("Welcome to Hangman!")
    
    while len(word_letters) > 0 and attempts_remaining > 0:
        # Display current status
        print(f"\nYou have {attempts_remaining} incorrect guesses left.")
        
        # Build the current word display (e.g., P Y T _ _ N)
        word_display = [letter if letter in guessed_letters else "_" for letter in word]
        print("Current word: ", " ".join(word_display))
        
        # Get user input
        user_guess = input("Guess a letter: ").upper()
        
        if len(user_guess) != 1 or not user_guess.isalpha():
            print("Invalid input. Please enter a single letter.")
            continue
            
        if user_guess in guessed_letters:
            print("You already guessed that letter. Try again.")
        elif user_guess in word_letters:
            print(f"Good job! '{user_guess}' is in the word.")
            guessed_letters.add(user_guess)
            word_letters.remove(user_guess)
        else:
            print(f"Sorry, '{user_guess}' is not in the word.")
            guessed_letters.add(user_guess)
            attempts_remaining -= 1
            
    # End of game results
    if attempts_remaining == 0:
        print(f"\nGame Over! You ran out of guesses. The word was: {word}")
    else:
        print(f"\nCongratulations! You guessed the word: {word}")

# Run the game
if __name__ == "__main__":
    play_hangman()