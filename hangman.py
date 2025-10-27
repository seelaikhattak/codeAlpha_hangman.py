import random

# Simplified Scope: Use a small list of 5 predefined words
word_list = ["PYTHON", "HANGMAN", "PROGRAM", "CODING", "SKILL"]

# Select a random word from the list
word_to_guess = random.choice(word_list)
word_length = len(word_to_guess)

# Game state variables
guessed_letters = set() # Store all letters the user has guessed
incorrect_guesses = 0
# Simplified Scope: Limit incorrect guesses to 6
max_incorrect_guesses = 3
print("Welcome to Hangman! 🤠")
print(f"The word has {word_length} letters.")

# Function to display the current state of the word


while incorrect_guesses < max_incorrect_guesses:
    # Check if the player has won
    if all(letter in guessed_letters for letter in word_to_guess):
        print("\n🎉 CONGRATULATIONS! You guessed the word:")
        print(word_to_guess)
        break

    # Display current game status
    print("-" * 30)
    print(f"Word: {display_word(word_to_guess, guessed_letters)}")
    print(f"Incorrect Guesses Left: {max_incorrect_guesses - incorrect_guesses}")
    # Display guessed letters in a sorted list for clarity
    print(f"Guessed Letters: {', '.join(sorted(list(guessed_letters)))}")
    print("-" * 30)

    # Basic console input
    guess = input("Guess a letter: ").upper() # Convert input to uppercase for consistency

    # Input validation and processing
    if len(guess) != 1 or not guess.isalpha():
        print("🛑 Invalid input. Please enter a single letter.")
        continue # Restart the loop for a new input

    if guess in guessed_letters:
        print(f"You already guessed the letter '{guess}'. Try again.")
    else:
        # Add the new valid guess to the set
        guessed_letters.add(guess)
        
        # Key Concept Used: if-else
        if guess in word_to_guess:
            print(f"✅ Good guess! '{guess}' is in the word.")
        else:
            print(f"❌ Sorry, '{guess}' is NOT in the word.")
            incorrect_guesses += 1
            
# Game over condition (exited the while loop)
if incorrect_guesses == max_incorrect_guesses:
    print("-" * 30)
    print("💀 GAME OVER! You ran out of incorrect guesses.")
    print(f"The word was: {word_to_guess}")