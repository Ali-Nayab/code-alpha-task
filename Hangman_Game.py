import random

# 5 words ki list
words = ["python", "robot", "laptop", "keyboard", "network"]

# Computer random word chunta hai
secret_word = random.choice(words)

guessed_letters = []     # jo letters player guess kar chuka hai
wrong_guesses = 0        # galat guesses ki ginti
max_wrong = 6            # sirf 6 galat guesses allowed

print("=== HANGMAN GAME ===")
print("Word mein", len(secret_word), "letters hain.")

while wrong_guesses < max_wrong:

    # Word ko dikhana (guess kiye hue letters ya "_")
    display = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display = display + letter + " "
        else:
            display = display + "_ "
    print("\nWord:", display)

    # Check karna ke player jeet gaya ya nahi
    if "_" not in display:
        print("Mubarak ho! Aap jeet gaye! Word tha:", secret_word)
        break

    print("Galat guesses:", wrong_guesses, "/", max_wrong)
    print("Guess kiye hue letters:", guessed_letters)

    # Player se letter lena
    guess = input("Ek letter guess karein: ").lower()

    # Input check karna
    if len(guess) != 1 or not guess.isalpha():
        print("Please sirf ek letter likhein.")
    elif guess in guessed_letters:
        print("Yeh letter aap pehle guess kar chuke hain.")
    else:
        guessed_letters.append(guess)

        if guess in secret_word:
            print("Sahi! '" + guess + "' word mein hai.")
        else:
            wrong_guesses = wrong_guesses + 1
            print("Galat! '" + guess + "' word mein nahi hai.")

# Agar 6 galat guesses ho gaye
if wrong_guesses == max_wrong:
    print("\nGame Over! Aap haar gaye. Word tha:", secret_word) 