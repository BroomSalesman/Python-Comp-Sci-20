from cache_primes_starter import is_prime
from time import sleep

def cache_primes(filename):
    """Checks whether each number in a text file is prime and stores the results in a dictionary.

        Args:
            filename (str): The name of the text file containing the numbers.

        Returns:
            dict: A dictionary containing each number as a key and a Boolean indicating if the number is prime or not
    """

    prime_cache = {}

    # Opens file and reads each number from each line
    with open(filename, "r") as file:
        numbers = file.read().splitlines()

    # Checks each to see if number is prime and stores the result in the dictionary
    for number in numbers:
        number = int(number)
        prime_cache[number] = is_prime(number)

    return prime_cache


# Calls the function using numbers.txt as the argument
results = cache_primes("numbers.txt")

print(results)

# Repeatedly asks the user to enter a number, print the cache, or quit the loop and print final cache
while True:
    number = input("\nEnter a whole positive number (p to print cache of previous numbers, q to quit): ")

    if number == "q":
        break
    # Prints the current cache if the user enters p
    elif number == "p":
        print(results)
    else:
        try:
            number = int(number)

            # Ensures user can't enter negative, 0, or 1 and have it passed off as a prime number
            if number <= 1:
                raise ValueError

            # Checks to see if number is already in cache, if not it runs is_prime function then stores it in cache
            elif number not in results:
                results[number] = is_prime(number)

            # Prints the current number from the user and whether its prime or not
            print(f"{number}: {results[number]}\n")

        # If user entered invalid input it tells them to enter it again.
        except ValueError:
            print("Invalid input. Please enter a whole positive number, p, or q.")
            sleep(1)

# Prints the final cache after the loop ends
print("Final cache:", results)
