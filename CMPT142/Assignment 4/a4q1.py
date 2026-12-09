from cache_primes_starter import is_prime
def cache_primes(filename):
    """Checks whether each number in a text file is prime and stores the results in a dictionary.

    Args:
        filename (str): The name of the text file containing the numbers.

    Returns:
        dict: A dictionary containing each number as a key and its Boolean prime status as its value.
    """

    prime_cache = {}

    # Opens the file and reads each number from a separate line
    with open(filename, "r") as file:
        numbers = file.read().splitlines()

    # Checks whether each number is prime and stores the result in the dictionary
    for number in numbers:
        number = int(number)
        prime_cache[number] = is_prime(number)

    return prime_cache


# Calls the function using numbers.txt as the argument
results = cache_primes("numbers.txt")

# Prints the dictionary containing the numbers and their corresponding prime status
print(results)
