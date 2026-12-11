
# PokeDex.py
#
# simple exercise on using dictionaries as a record in a list of records
#
# first written by Jeff Long, July 2024
# for CMPT 141, University of Sasktchewan


def make_record(species, ptype, lv):
    """ creates a record for a pokemon in a standardized format
    
    :params:
        species: (string) pokemon species, e.g. squirtle
        ptype: (string) pokemon's elemental type, e.g. water
        lvl: (int) pokemon's battle level
        
    :return:
        dictionary with keys "Species", "Type" and "Level"
    """
    return { "Species":species, "Type":ptype, "Level":lv }


print("Welcome to PokeDex Logger!")

pokedex = []
keep_adding = "y"

while keep_adding == "y":
    print("Enter info for newly-caught Pokemon")
    species = input("Pokemon's species? ")
    ptype = input("Pokemon's type? ")
    level = int(input("Pokemon's level? "))
    record = make_record(species, ptype, level)
    pokedex.append(record)
    
    print("----")
    keep_adding = input("Are there more pokemon to add (y/n)? ").lower()
    
    
    
print("Logging complete. Printing final PokeDex.")
print(pokedex)

