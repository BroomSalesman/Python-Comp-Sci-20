from time import sleep

all_pokemon_types = {1:'Bug', 2:'Dark', 3:'Dragon', 4:'Electric', 5:'Fairy', 6:'Fighting', 7:'Fire', 8:'Flying', 9:'Ghost', 10:'Grass', 11:'Ground', 12:'Ice', 13:'Normal', 14:'Poison', 15:'Psychic', 16:'Rock', 17:'Steel', 18:'Water'}


def pokedex_log(species, types, level):
    """Creates and returns a dictionary containing a Pokemon's information.

    Parameters:
        species (str): The  Pokemon's species name.
        pokemon_type (string): The Pokemon's elemental type(s).
        level (int): The Pokemon's level.

    Returns:
        dict: A dictionary containing the Pokemon's species, type, and level, all as strings.
    """

    return dict(Species = species, Type = types, Level = str(level))


def get_pokemon_species():
    """Prompts the user for a Pokemon species and formats the input"""

    species  = input("Enter Pokemon Species:")
    return species.rstrip().capitalize()


def get_pokemon_type():

    print("Here's a list of Pokemon types and their assigned numbers.")
    #sleep(0.5)
    print(all_pokemon_types)
    #sleep(1)

    while True:
        try:
            type_key = int(input("Enter the number assigned to your Pokemon's type (enter 0 to see the list again): "))


            if type_key == 0:
                print("Here's a list of Pokemon types and their assigned numbers:")
                print(all_pokemon_types)
                sleep(2.5)


            elif type_key in range(1, 19):
                break

            # Integer outside of allowed range (1 - 19) raises error
            else:
                raise ValueError

        except:
            print("Invalid Input. Enter a whole number from 1 to 18.")
            sleep(1.5)


    # Checks to see if the pokemon has a second type, if it does it makes user select a new number
    print("Is your Pokemon a single or dual type Pokemon? Examples: Pikachu - Electric,  Gengar - Ghost and Poison")
    sleep(1.5)

    while True:
        choose_dual = input("Enter '1' if you're Pokemon is a single type and '2' if it is a dual type.").rstrip()

        if choose_dual not in ["1", "2"]:
            print("Invalid Input. Try again.")
            sleep(0.75)

        # Returns first type, function ends here
        elif choose_dual == "1":
            return all_pokemon_types[type_key]

        # Runs the same type selection logic except previous type cant be selected again
        elif choose_dual == "2":
            while True:
                try:
                    type_key2 = int(input("Enter the  number assigned to your Pokemon's second type.  (enter 0 to see the list again): "))

                    if type_key2 == 0:
                        print("Here's a list of Pokemon types and their assigned numbers:")
                        print(all_pokemon_types)
                        #sleep(2.5)

                    elif type_key2 in range(1, 19) and type_key2 != type_key:
                        return (f"{all_pokemon_types[type_key]} and {all_pokemon_types[type_key2]}")

                    else:
                        raise ValueError

                except:
                    print("Invalid Input. Enter a whole number from 1 to 18. Do not select a duplicate type.")
                    sleep(1)






def get_positive_int():
    """Prompts the user to enter a positive integer until valid input is provided.

    Returns:
        int: Valid positive integer
    """

    while True:
        try:
            number = int(input("Enter a positive whole number (no decimals)."))

            if number < 0:
                raise ValueError
            break

        except:
            print("Invalid input, enter a whole positive number.")
            sleep(1)

    return number


pokedex = []



print("Welcome to your Pokedex Logger.")
print("Enter info for your newly caught or hatched Pokemon.")


while True:

    pokemon_species = get_pokemon_species()
    pokemon_type = get_pokemon_type()
    print("Now you will be asked to enter the Pokemon's level")
    sleep(1)
    pokemon_level = get_positive_int()

    entry = pokedex_log(pokemon_species, pokemon_type, pokemon_level)

    pokedex.append(entry)


    more_pokemon = input("Are there more pokemon to add (y/n)? ").strip().lower()

    if more_pokemon == "n":
        break

    elif more_pokemon == "y":
        continue

    elif more_pokemon not in ["y", "n"]:
        print("Incorrect input. Please enter 'y' or 'n'.")
        continue

print("Logging complete. Printing final PokeDex.")
print(pokedex)

