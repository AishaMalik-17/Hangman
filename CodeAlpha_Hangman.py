import random

WORDS = ["python", "internship", "variable", "function", "developer"]


def play():
    word = random.choice(WORDS)
    guessed = []
    tries = 6

    while tries > 0:
        shown = " ".join(ch if ch in guessed else "_" for ch in word)
        print("\nWord:", shown)

        if "_" not in shown:
            print("You won!")
            return

        guess = input(f"Enter a letter ({tries} tries left): ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
        elif guess in guessed:
            print("You already guessed that.")
        else:
            guessed.append(guess)
            if guess not in word:
                tries -= 1
                print("Wrong!")

    print(f"\nGame over! The word was '{word}'.")


play()
