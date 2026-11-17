# Labeeb Farooqi
# HPO267
# 11432366

from random import randint
from time import sleep


# Generates a random target number from 1 to 10.
target = randint(1, 10)
delay = 1.5
tries = 0

while True:
    try:
        guess = int(input("\nGuess a whole number from 1 to 10: "))

    # Handles inputs that cannot be converted to integers.
    except ValueError:
        print("\nInvalid Attempt: That's not a whole number. Enter a whole number from 1 to 10 without additional characters.")
        sleep(delay)

    # Checks whether the guess is within the permitted range and compares it to the target.
    else:
        if guess < 1:
            tries += 1
            print("\nWay too low! The number is from 1 to 10.")
            sleep(delay)

        elif guess > 10:
            tries += 1
            print("\nWay too high! The number is from 1 to 10")
            sleep(delay)

        elif guess < target:
            tries += 1
            print("\nToo low! Guess again.")
            sleep(delay)

        elif guess > target:
            tries += 1
            print("\nToo high! Guess again.")
            sleep(delay)

        else:
            tries += 1
            print(f"\n{target} was the correct number. It took you {tries} attempt(s) to guess it.")
            break
