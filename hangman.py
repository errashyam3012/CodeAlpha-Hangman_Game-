import random
# -------------------------------
# Hangman Game - CodeAlpha Project
# -------------------------------

easy_words = [
    "apple", "chair", "house", "school", "camera",
    "banana", "orange", "pencil", "window", "garden",
    "river", "tiger", "monkey", "doctor", "market",
    "flower", "friend", "family", "rocket", "planet"
]

medium_words = [
    "computer", "keyboard", "internet", "football",
    "hospital", "notebook", "airplane", "elephant",
    "umbrella", "building", "sandwich", "backpack",
    "mountain", "chocolate", "pineapple"
]

hard_words = [
    "programming", "developer", "algorithm",
    "artificial", "engineering", "cybersecurity",
    "communication", "architecture", "microprocessor",
    "documentation", "responsibility", "encyclopedia",
    "authentication", "transportation", "configuration"
]


def play_game():

    print("=" * 50)
    print("        WELCOME TO HANGMAN GAME")
    print("=" * 50)

    print("\nChoose Difficulty")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    choice = input("Enter your choice (1/2/3): ")

    if choice == "1":
        secret_word = random.choice(easy_words)
    elif choice == "2":
        secret_word = random.choice(medium_words)
    else:
        secret_word = random.choice(hard_words)

    guessed_letters = []
    wrong_guesses = 0
    max_wrong = 6

    print("\nHint: The word starts with:", secret_word[0].upper())

    while wrong_guesses < max_wrong:

        display = ""

        for letter in secret_word:
            if letter in guessed_letters or letter == secret_word[0]:
                display += letter + " "
            else:
                display += "_ "

        print("\nWord:", display)
        print("Wrong guesses left:", max_wrong - wrong_guesses)

        if guessed_letters:
            print("Guessed Letters:", " ".join(sorted(guessed_letters)))

        if "_" not in display:
            print("\n🎉 Congratulations!")
            print("You guessed the word:", secret_word.upper())
            print("⭐ Your Score:", max_wrong - wrong_guesses)
            return

        guess = input("\nEnter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("❌ Please enter only one alphabet letter.")
            continue

        if guess in guessed_letters:
            print("⚠ You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("✅ Correct Guess!")
        else:
            wrong_guesses += 1
            print("❌ Wrong Guess!")

    print("\n💀 GAME OVER")
    print("The correct word was:", secret_word.upper())


while True:
    play_game()

    again = input("\nDo you want to play again? (yes/no): ").lower()

    if again != "yes":
        print("\nThanks for playing Hangman!")
        print("Have a great day 😊")
        break