"""
Author: Olagunju Temitope Moses
Date: 24th of August 2026
Assignment Title: PYTDE assignment 03 - Codebreaker Challenge(8%)
Description: A text-based puzzle game where players (or the computer) guess a secret code.
The game features file I/O for saving settings and scoreboards, multiple difficulty levels,
and a coin toss to determine roles (code generator vs. code guesser).
"""

import random
import os

default_game_settings = {
    "player1_type": "human",
    "player2_type": "machine",
    "code_length": 4,
    "max_attempts": 15,
    "difficulty": "Normal"
}

game_settings = default_game_settings.copy()

DATA_FOLDER = "data"
SCOREBOARD_FILE = os.path.join(DATA_FOLDER, "scoreboards.txt")
SETTINGS_FILE = os.path.join(DATA_FOLDER, "settings.txt")
GAME_RECORDS_FILE = os.path.join(DATA_FOLDER, "game_records.txt")

def read_file(filename):
    try:
        with open(filename, 'r') as file:
            lines = []

            for line in file:
                clean_lines = line.strip()
                lines.append(clean_lines)
            return lines

    except Exception as e:
        print(f"Error reading file {filename}: {e}")
        return []


def write_file(filename, data):
    try:
        with open(filename, 'w') as file:

            for item in data:
                file.write(item)
                file.write("\n")

    except Exception as e:
        print(f"Error writing file {filename}: {e}")
        return []
    

def append_to_file(filename, data):
    try:
        with open(filename, 'a') as file:
            file.write(data)
            file.write("\n")

    except Exception as e:
        print(f"Error appending to file {filename}: {e}")
        return []


def coin_toss():
    return random.choice(['code_generator', 'code_guesser'])


def generate_secret_code(code_length):
    if code_length > 10:
        raise ValueError("Code length cannot be greater than 10 unique digits.")

    digits = random.sample("0123456789", code_length)

    return "".join(digits)


def get_player_input(prompt):
    try:
        return input(prompt)
    except Exception as e:
        print(f"Error getting input: {e}")
        return ""

    
def generate_hint(secret_code, hint_length=2):
    return secret_code[:hint_length]


def evaluate_guess(secret_code, guess):
    correct_position = 0
    correct_digit_wrong_position = 0

    unmatched_secret = []
    unmatched_guess = []

    for i in range(len(secret_code)):
        if secret_code[i] == guess[i]:
            correct_position += 1
        else:
            unmatched_secret.append(secret_code[i])
            unmatched_guess.append(guess[i])

    for digit in unmatched_guess:
        if digit in unmatched_secret:
            correct_digit_wrong_position += 1
            unmatched_secret.remove(digit)

    return(correct_position, correct_digit_wrong_position)


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')



def create_default_settings_file():
    settings_list = []
    for key, value in default_game_settings.items():
        settings_list.append(f"{key}={value}")

    write_file(SETTINGS_FILE, settings_list)
    print("Default settings file created successfully.")

def load_settings():
    lines = read_file(SETTINGS_FILE)
    for line in lines:
        key, value = line.split('=')

        if value.isdigit():
            value = int(value)

        game_settings[key] = value


def save_settings():
    settings_list = []

    for key, value in game_settings.items():
        settings_list.append(f"{key}={value}")

    write_file(SETTINGS_FILE, settings_list)


def update_scoreboard(message):
    append_to_file(SCOREBOARD_FILE, message)


def display_splash_screen():
    clear_screen()
    print("="*40)
    print("Welcome to Codebreaker Challenge!")
    print("="*40)


def display_menu():
    print("1. Setup Game")
    print("2. View Scoreboard")
    print("3. Set Difficulty Level")
    print("4. Start the Game")
    print("5. Quit")


def setup_game():
    clear_screen()
    print("Game Setup")

    game_settings["player1_type"] = get_player_input("Player 1 type (human/machine); ").strip().lower()
    game_settings["player2_type"] = get_player_input("Player 2 type (human/machine); ").strip().lower()

    role = coin_toss()
    print(f"The coin toss decided: Player 1 is the {role}!")
    override = get_player_input("Do you want to override this? (y/n): ").strip().lower()
    if override == 'y':
        pass

    while True:
        length_input = get_player_input("Enter code length (1-10): ").strip()
        if length_input.isdigit() and 1 <= int(length_input) <= 10:
            game_settings["code_length"] = int(length_input)
            break
        else:
            print("Invalid input. Please enter a number between 1 and 10.")

    while True:
        attempts_input = get_player_input("Enter max attempts: ").strip()
        if attempts_input.isdigit() and int(attempts_input) > 0:
            game_settings["max_attempts"] = int(attempts_input)
            break
        else:
            print("Invalid input. Please enter a positive number.")

    save_settings()
    print("\nGame settings updated and saved successfully!")
    input("Press Enter to return to the main menu...")

def view_scoreboard():
    clear_screen()
    scores = read_file(SCOREBOARD_FILE)
    if not scores:
        print("No scores recorded yet.")
    else:
        for score in scores:
            print(score)

    input("\nPress Enter to return to the menu...")


def set_difficulty():
    clear_screen()
    print("Select difficulty: Easy / Normal / Hard")

    choice = get_player_input("Select difficulty: ").strip().capitalize()

    if choice in ["Easy", "Normal", "Hard"]:
        game_settings["difficulty"] = choice
        save_settings()
        print(f"Difficulty set to {choice}!")
    else:
        print("Invalid choice. Difficulty not changed.")

    input("Press Enter to continue...")


def get_secret_code():
    code_length = game_settings["code_length"]
    generator_type = game_settings["player1_type"]

    if generator_type == "human":
        print(f"\nPlayer 1, please think of a {code_length}-digit secret with unique numbers.")
        input("Press Enter when you are ready for Player 2 to start guessing...")
        return None
    else:
        secret_code = generate_secret_code(code_length)
        print(f"\nThe machine has generated a {code_length}-digit secret code.")
        print("The code is kept secret!")
        return secret_code
    

def get_guess(player_label):
    code_length = game_settings["code_length"]

    if player_label == "human":
        while True:
            guess = get_player_input(f"Enter your code {code_length}-digit guess: ").strip()
            if guess.isdigit() and len(guess) == code_length and len(set(guess)) == code_length:
                return guess
            else:
                print(f"Invalid guess. Must be exactly {code_length} unique digits.")

    else:
        guess = generate_secret_code(code_length)
        print(f"Machine guesses: {guess}")
        return guess
    

def print_guess_table(guesses):
    print(f"\n{'Guess':<10} | {'Correct Pos':<12} | {'Misplaced':<10}")
    print("_" * 40)
    for guess, correct_pos, misplaced in guesses:
        print(f"{guess:<10} | {correct_pos:<12} | {misplaced:<10}")
    print()

def play_game():
    clear_screen()
    print("_" * 40)
    print("Starting Codebreaker Challenge")
    print("_" * 40)

    secret_code = get_secret_code()

    attempts = 0
    max_attempts = game_settings["max_attempts"]
    guesses = []

    while attempts < max_attempts:
        print(f"\nAttempt {attempts + 1} of {max_attempts}")

        guesser_type = game_settings["player2_type"]
        guess = get_guess(guesser_type)
        attempts += 1

        if secret_code is not None:
            correct_pos, misplaced = evaluate_guess(secret_code, guess)
            guesses.append((guess, correct_pos, misplaced))
            print_guess_table(guesses)

            if correct_pos == game_settings["code_length"]:
                print(" Congratulations! You cracked the code!")
                update_scoreboard(f"Player 2 won in {attempts} attempts!")
                break

        else:
            while True:
                cp_input = get_player_input("How many digits are in the correct position?")
                mp_input = get_player_input("How many digits are correct but in the wrong position?")

                if cp_input.isdigit() and mp_input.isdigit():
                    cp = int(cp_input)
                    mp = int(mp_input)

                    if cp + mp <= game_settings["code_length"]:
                        break
                    else:
                        print("Invalid feedback. Please try again.")
                else:
                    print("Invalid feedback. Please try again.")

            guesses.append((guess, cp, mp))
            print_guess_table(guesses)

            if cp == game_settings["code_length"]:
                print("Congratulations! Player 2 cracked the code!")
                update_scoreboard(f"Player 2 won in {attempts} attempts!")
                break


    if attempts == max_attempts and (not guesses or guesses[-1][1] != game_settings["code_length"]):
        print(f"\n Game over! You ran out of attempts.")
        if secret_code is not None:
            print(f"The secret code was: {secret_code}")
        update_scoreboard(f"Player 2 lost after {attempts} attempts.")

    input("\nPress Enter to return to the main menu...")


def main():
    if not os.path.exists(DATA_FOLDER):
        os.makedirs(DATA_FOLDER)

    if not os.path.exists(SETTINGS_FILE):
        create_default_settings_file()

    load_settings()

    initial_role = coin_toss()
    print(f"Initial coin toss: Player 1 is the {initial_role}!")
    input("\nPress Enter to continue to the main menu...")

    while True:
        display_splash_screen()
        display_menu()

        choice = get_player_input("Enter your choice (1-5): ").strip()

        if choice == "1":
            setup_game()
        elif choice == "2":
            view_scoreboard()
        elif choice == "3":
            set_difficulty()
        elif choice == "4":
            play_game()
        elif choice == "5":
            print("Thanks for playing Codebreaker Challenge developed by mr_temitope! Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5 .")
            input("Press enter to try again...")


if __name__ == "__main__":
    main()