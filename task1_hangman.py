
import random


def play_hangman():
    
    words = ["python", "hangman", "internship", "keyboard", "developer"]

    secret_word = random.choice(words)

    guessed_letters = []      
    wrong_guesses = 0         
    max_wrong = 6             

    print("=" * 40)
    print("       WELCOME TO HANGMAN")
    print("=" * 40)
    print(f"The word has {len(secret_word)} letters.")
    print("You are allowed 6 wrong guesses. Good luck!\n")

    
    while wrong_guesses < max_wrong:
        
        display = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display += letter + " "
            else:
                display += "_ "

        print("Word: ", display.strip())
        print(f"Wrong guesses: {wrong_guesses}/{max_wrong}")

        
        if "_" not in display:
            print("\n🎉 Congratulations! You guessed the word:", secret_word)
            return

        
        guess = input("Guess a letter: ").lower().strip()

        
        if len(guess) != 1 or not guess.isalpha():
            print("⚠  Please enter a single letter.\n")
            continue

        if guess in guessed_letters:
            print("⚠  You already guessed that letter.\n")
            continue

    
        guessed_letters.append(guess)

        
        if guess in secret_word:
            print("✅ Good guess!\n")
        else:
            wrong_guesses += 1
            print("❌ Wrong guess!\n")

    
    print("💀 Game over! You ran out of guesses.")
    print("The word was:", secret_word)


if __name__ == "__main__":
    play_hangman()
