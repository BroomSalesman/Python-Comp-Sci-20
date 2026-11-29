# Labeeb Farooqi
# HPO267
# 11432366
from time import sleep
import random


def get_name():
    """
    Collects and formats the user's first, middle, and last name.

    Returns:
        Three strings: formatted first name, middle name, and last name
    """

    #Takes each name as an input and splits each component of the name (divide by spaces) into a list
    first_list = (input("Enter first name (remember to use ^ or * if needed): ")).split()
    middle_list = (input("Enter middle name (press enter if you dont have one, refer to ^ and * usage if needed): ")).split()
    last_list = input("Enter last name (refer to ^ and * usage if needed): ").split()

    raw_names = [first_list, middle_list, last_list]

    #Initializes a list with empty lists inside to put the formatted names inside
    edited_names = [[], [], []]

    """Uses nested loops to go through the each item in the three lists, and
    capitalizes each part of the names while preserving medial capitals and
    intentional lowercases"""

    for name in range(len(raw_names)):
        for part in range(len(raw_names[name])):
            edited_part = (raw_names[name][part].title()).replace("^", "")

            # Removes trailing "*" to prevent index errors later
            edited_part = edited_part.rstrip("*")

            #adds each name as an item in a sublist categorized by first, middle and last name
            edited_names[name].append(edited_part)

            """Counts how many asterisks are in each part of the name and
            runs the loop that many times to slice and replace each asterisk and the letter after it with the lowercase version of the letter after it"""

            for i in range(edited_names[name][part].count("*")):
                asterisk_index = edited_names[name][part].index("*")

                if asterisk_index == len(edited_names[name][part]) - 1:
                    edited_names[name][part] = edited_names[name][part].rstrip('*')

                #Uses slicing to replace a * and the letter after it with the lowercase version, eliminating the "*"
                edited_names[name][part] = edited_names[name][part][:asterisk_index] + edited_names[name][part][asterisk_index+1: asterisk_index+2].lower() + edited_names[name][part][asterisk_index+2:]

    return " ".join(edited_names[0]), " ".join(edited_names[1]), " ".join(edited_names[2])


def create_initials(first, middle, last):
    """
    Takes the first character of three strings to create initials.

    Args:
        first (str): The first name.
        middle (str): The middle name.
        last (str): The last name.

    Returns:
        str: The initials in uppercase.
"""

    if middle == "":
        return (first[0] + "X" + last[0]).upper()

    return (first[0]+middle[0]+last[0]).upper()

def username_generator(text):
    """Generates a username by adding a random three-digit number to the provided text."""
    number = str(random.randint(100, 999))
    return initials + number


print("You will be prompted to enter your first, middle, and last name one by one in the console.")

print("Before you do, please read how to enter it correctly.")
sleep(3)

print("If part of your name has internal capitalization (i.e, McDaniels), enter a caret (^) between the lowercase and uppercase letter.\n")
sleep(1.5)

print("Example: McDaniels would be typed in as Mc^Daniels")
sleep(2)

print("\nIf parts of your name are intentionally not capitalized (i.e, van Beethoven), type an asterisk (*) before the non-capitalized part of the name")
sleep(1.5)

print("Example: Uz zama would be typed in as Uz *zama, van Beethoven would be *van Beethoven")
sleep(2.5)

print("\nYou can do this with your name even if it has a hyphen before the lower case part. \nJean-de-Dieu would be written as Jean-^de-Dieu")

print("\nYou will now be prompted to enter each part of your name. If you don't have a middle press enter without typing anything.")
sleep(3)


first_name, middle_name, last_name = get_name()
user_initials = create_initials(first_name, middle_name, last_name)

print("Your username has been generated" + first_name + " " + middle_name + " " +last_name +"." + username_generator(user_initials))

