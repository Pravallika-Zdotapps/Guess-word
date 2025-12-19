
import random
from word_loader import load_words, prepare_word_sets

def choose_game_mode():
    print("Choose Game Mode:")
    print("1. Computer vs Player (You guess)")
    print("2. Player vs Computer (Computer guesses)")

    choice = input("Enter 1 or 2: ").strip()

    if choice == "1":
        return "COM_VS_PLAYER"
    elif choice == "2":
        return "PLAYER_VS_COM"
    else:
        print("❌ Invalid choice. Try again.\n")
        return choose_game_mode()

def choose_difficulty():
    print("Choose Difficulty:")
    print("1. Easy   (4 letters)")
    print("2. Medium (5 letters)")
    print("3. Hard   (6 letters)")

    choice = input("Enter 1, 2, or 3: ").strip()

    if choice == "1":
        return "easy", 4
    elif choice == "2":
        return "medium", 5
    elif choice == "3":
        return "hard", 6
    else:
        print("❌ Invalid choice. Try again.\n")
        return choose_difficulty()


DEBUG = False   # change to False later

def pick_secret_word(word_sets, difficulty):
    secret_word = random.choice(word_sets[difficulty])
    if DEBUG:
        print(f"[DEBUG] Secret word selected: {secret_word}")
    return secret_word




def get_valid_guess(word_length):
    """
    Takes user input and validates it.
    """
    while True:
        guess = input(f"Enter your guess ({word_length} letters): ").strip().upper()

        if not guess.isalpha():
            print("❌ Only alphabets allowed.")
        elif len(guess) != word_length:
            print(f"❌ Word must be exactly {word_length} letters.")
        else:
            return guess


def count_letter_matches(secret, guess):
    """
    Counts matching letters ignoring position.
    Each letter can be matched only once.
    """
    secret_letters = list(secret)
    match_count = 0

    for ch in guess:
        if ch in secret_letters:
            match_count += 1
            secret_letters.remove(ch)

    return match_count
def confirm_exact_match():
    """
    Ask user if the guessed word is exactly correct.
    """
    while True:
        ans = input("Is this your exact word? (y/n): ").strip().lower()
        if ans in ("y", "n"):
            return ans == "y"
        print("❌ Please enter 'y' or 'n'.")

def computer_vs_player(word_sets):
    difficulty, word_length = choose_difficulty()
    secret_word = pick_secret_word(word_sets, difficulty)

    print(f"\n🤖 Computer has selected a word of length {word_length}.")
    print("Start guessing!\n")

    attempts = 0

    while True:
        guess = get_valid_guess(word_length)
        attempts += 1

        if guess == secret_word:
            print(f"\n🎉 You guessed the word '{secret_word}' in {attempts} attempts!")
            break

        matches = count_letter_matches(secret_word, guess)

        if matches == word_length:
            print("⚠️ All letters match, but order is wrong. Try rearranging!\n")
        else:
            print(f"✅ Matching letters: {matches}\n")

def player_vs_computer(word_sets):
    difficulty, word_length = choose_difficulty()
    possible_words = word_sets[difficulty].copy()

    print(f"\n🧠 Think of a secret {word_length}-letter word.")
    print("Computer will try to guess it.")
    print("After each guess, enter number of matching letters.\n")

    attempts = 0

    while True:
        if not possible_words:
            print("❌ No possible words left. Are you sure your feedback was correct?")
            break

        guess = random.choice(possible_words)
        attempts += 1

        print(f"🤖 Computer guess #{attempts}: {guess}")

        matches = input("Enter matching letters count: ").strip()

        if not matches.isdigit():
            print("❌ Please enter a number.\n")
            continue

        matches = int(matches)

        if matches == word_length:
            print(f"\n🎉 Computer guessed your word '{guess}' in {attempts} attempts!")
            break

        # Filter words based on feedback
        possible_words = [
            word for word in possible_words
            if count_letter_matches(word, guess) == matches
        ]

        # print(f"🔍 Possible words remaining: {len(possible_words)}\n")

def dual_guess_game(word_sets):
    difficulty, word_length = choose_difficulty()

    # Computer secret
    computer_secret = pick_secret_word(word_sets, difficulty)

    # Computer possibilities for guessing player's word
    possible_words = word_sets[difficulty].copy()

    print(f"\n🤖 Computer has chosen a {word_length}-letter word.")
    print(f"🧠 You think of a {word_length}-letter secret word (don’t tell me 😉).")
    print("Whoever guesses correctly FIRST wins!\n")

    round_no = 1

    while True:
        print(f"🔁 Round {round_no}")

        # ---------- PLAYER TURN ----------
        player_guess = get_valid_guess(word_length)

        if player_guess == computer_secret:
            print("\n🎉 YOU WIN!")
            print(f"You guessed the computer’s word: {computer_secret}")
            break
        else:
            matches = count_letter_matches(computer_secret, player_guess)
            if matches == word_length:
                print("⚠️ All letters match, but order is wrong.")
            else:
                print(f"✅ Your match count: {matches}")

        # ---------- COMPUTER TURN ----------
        if not possible_words:
            print("\n❌ Computer has no valid guesses left.")
            print("YOU WIN by default!")
            break

        computer_guess = random.choice(possible_words)
        print(f"🤖 Computer guesses: {computer_guess}")

        user_input = input(
            f"Enter matching letters count (0–{word_length}): "
        ).strip()

        if not user_input.isdigit():
            print("❌ Invalid input. Enter a number.")
            continue

        match_count = int(user_input)

        if match_count == word_length:
            if confirm_exact_match():
                print("\n🤖 COMPUTER WINS!")
                print(f"Computer guessed your word: {computer_guess}")
                break
            else:
                print("⚠️ All letters correct, but order is wrong. Computer will try again.")

                # Remove this guess so it won't repeat
                possible_words = [
                    w for w in possible_words
                    if w != computer_guess
                ]
        else:
            possible_words = [
                w for w in possible_words
                if count_letter_matches(w, computer_guess) == match_count
            ]
            print(f"🔍 Computer remaining possibilities: {len(possible_words)}")

        print("-" * 40)
        round_no += 1

    print("\n🏁 GAME OVER")

def main():
    words = load_words()
    word_sets = prepare_word_sets(words)

    dual_guess_game(word_sets)

if __name__ == "__main__":
    main()
