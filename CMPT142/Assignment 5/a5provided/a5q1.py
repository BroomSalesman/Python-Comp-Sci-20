# Labeeb Farooqi
# HPO267
# 11432366


def reverse_phrase(sentence):
    """Splits a sentence into individual words and calls the recursive function to print them in reverse order.

        Parameters:
            sentence (str): The original sentence to be reversed.
    """

    words = sentence.split()
    reverse_phrase_recursive(words, len(words))

def reverse_phrase_recursive(words, n):
    """Prints the words in reverse order using recursion.

        Parameters:
            words (list): A list of words to be printed in reverse order
            n (int): The number items in the list words
    """


    # Stops calling the function once all words have been printed
    if n == 0:
        return None

    print(words[n-1], end = " ")
    reverse_phrase_recursive(words, n - 1)


reverse_phrase("DO I CHOOSE YOU PIKACHU")
