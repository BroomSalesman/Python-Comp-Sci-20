# Labeeb Farooqi
# HPO267
# 11432366

def read_data(filename):
    """ reads in data about treasures.
    Each treasure has a name, value, and weight

    filename: string. Name of a CSV file where treasures
        are listed 1 per line.
    return: a list of records (dictionaries). Each record
        has the keys "name", "value", and "weight"
    """
    f = open(filename, 'r')
    L = []
    for line in f:
        line = line.rstrip().split(",")
        treasure = {"name": line[0],
                    "value": int(line[1][1:]),
                    "weight": int(line[2]) }
        L.append(treasure)
    return L



def best_value(treasures, space):
    """Returns the max total value of treasures that can fit in the available space.

    Args:
        treasures (list): A list of treasure dictionaries
        space (int): The remaining capacity of the bag

    Returns:
        int: Maximum total value of treasures that can fit
    """

    # Returns 0 to stop recursive calls since there is no more possibility  are no treasures left, return 0
    if len(treasures) == 0:
        return 0

    # Look at the first treasure in the list
    treasure = treasures[0]

    # Find the best value if we skip this treasure
    skip_value = best_value(treasures[1:], space)

    # Checks to see if we have enough room to run another take value
    if treasure["weight"] <= space:

        # Find the value if we take this treasure
        take_value = treasure["value"] + best_value(
            treasures[1:], space - treasure["weight"])

        # Return whichever option gives us more money
        if take_value > skip_value:
            return take_value

    #Returns the best possible value
    return skip_value



file = "room3.txt"
treasures = read_data(file)
print(treasures, 300)
