"""
File: creature_combat.py
Author: Somtochi Izugbara
Date: 9/10/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: Have two creatures fight each other until one of them wins.
"""

# threshold for toughness
MINIMUM_TOUGHNESS = 1

if __name__ == "__main__":

    # first creature's stats
    creature1_name = input("What is the name of the first creature? ")
    creature1_power = int(input("What is the power of the first creature? "))
    creature1_toughness = int(input("What is the toughness of the first creature? "))

    # second creature's stats
    creature2_name = input("What is the name of the second creature? ")
    creature2_power = int(input("What is the power of the second creature? "))
    creature2_toughness = int(input("What is the toughness of the second creature? "))

    # calculate new power and toughness after combat
    print(f"The first creature now has ({creature1_power}, {creature1_toughness - creature2_power})")
    print(f"The second creature now has ({creature2_power}, {creature2_toughness - creature1_power})")

    # logic to print the outcome based on new toughness
    if (creature1_toughness - creature2_power) < MINIMUM_TOUGHNESS and (creature2_toughness - creature1_power) < MINIMUM_TOUGHNESS:
        print("Both creatures die in mutual combat.")
    elif (creature1_toughness - creature2_power) >= MINIMUM_TOUGHNESS and (creature2_toughness - creature1_power) < MINIMUM_TOUGHNESS:
        print(f"{creature2_name} has died, {creature1_name} wins")
    elif (creature1_toughness - creature2_power) < MINIMUM_TOUGHNESS and (creature2_toughness - creature1_power) >= MINIMUM_TOUGHNESS:
        print(f"{creature1_name} has died, {creature2_name} wins")
    elif (creature1_toughness - creature2_power) >= MINIMUM_TOUGHNESS and (creature2_toughness - creature1_power) >= MINIMUM_TOUGHNESS:
        print("Both creatures live to fight another day.")

