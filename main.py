"""

projekt_2.py: druhý projekt do Engeto Online Python Akademie

autor: Ilona Svatošová
email: svatosova.ilona88@gmail.com
"""
from datetime import datetime
import random

EMPTY_LINE = "-----------------------------------------------"


def create_secret(length):
    """
    :param length: length of secret number
    :return: secret number
    """
    secret = ""

    while len(secret) < length:
        digit = str(random.randint(0, 9))

        # Explicit checks:
        # 1. The first digit (len == 0) must not be '0'
        # 2. The digit must not repeat (not in secret)
        if len(secret) == 0 and digit == "0":
            continue
        if digit in secret:
            continue

        secret += digit
    return secret


def print_bulls(bulls):
    if bulls == 1:
        print("1 bull", end=", ")
    else:
        print(f"{bulls} bulls", end=", ")


def print_cows(cows):
    if cows == 1:
        print("1 cow")
    else:
        print(f"{cows} cows")


def start_game():
    """
    main method
    """
    print(
        "Hi there!\n"
        "-----------------------------------------------\n"
        "I've generated a random 4 digit number for you.\n"
        "Let's play a bulls and cows game."
    )
    secrets_length = 4
    secrets = create_secret(secrets_length)
    attempt = None
    attempt_number = 0
    while secrets != attempt:
        attempt_number = attempt_number + 1
        print(EMPTY_LINE)
        attempt = input("Enter number: ")
        print(EMPTY_LINE)
        if len(attempt) != secrets_length:
            print("The number must have exactly 4 digits.")
            continue
        if not attempt.isdigit():
            print("Enter digits only.")
            continue
        if attempt[0] == '0':
            print("The number must not start with zero.")
            continue
        if len(set(attempt)) != secrets_length:
            print("The number must not contain repeating digits.")
            continue

        digits_to_compare = list(zip(attempt, secrets))
        bulls = sum([a == b for (a, b) in digits_to_compare])

        cows = sum([x in secrets for x in attempt]) - bulls
        print_bulls(bulls)
        print_cows(cows)

    print(f"Correct, you've guessed the right number in {attempt_number} guesses!")


def entry_point():
    while True:
        start_time = datetime.now()
        start_game()
        end_time = datetime.now()

        print(f"Your time is: {end_time - start_time}")

        restart = input("Do you want to play again? (y/n): ")
        if restart.lower() == 'n':
            break


if __name__ == '__main__':
    entry_point()
