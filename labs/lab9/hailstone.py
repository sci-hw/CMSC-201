"""
File: hailstone.py
Author: Somtochi Izugbara
Date: 11/3/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: This file contains python code that implements the "flight"
  of a hailstone, following the HOTPO rules (also known as the Collatz
  Conjecture), recursively
"""

# NO CONSTANTS NEEDED, THE NUMBERS USED IN flight() ARE
#    PART OF A FORMULA/MATHEMATICAL CONJECTURE

def flight(height):
    """
    recursively calculates the path of a hailstone
    :param height: the height of the hailstone
    :return: a recursive call, which at the end returns the number
        of "steps"taken for the hailstone to reach a height of 1
    """
    if height == 1:
        print('Height of 1')
        return 0
    if height <= 0:
        print(f"Invalid height of {height}")
    elif height % 2 == 0:
        print(f'Height of {height}')
        return flight(height // 2) + 1
    else:
        print(f'Height of {height}')
        return flight(height * 3 + 1) + 1

    #### BASE CASES:
    # if height is zero or lower, print out an "invalid" message and return 0

    # stops when it reachs height of 1 (the ground)

    #### RECURSIVE CASES:
    # if the current height is even, divide it by 2

    # if the current height is odd, multiply it by 3, then add 1


if __name__ == "__main__":

    print("Welcome to the Hailstone Simulator!")
    msg = "Please enter a height for the hailstone to start at: "
    start_height = int(input(msg))
    steps =  flight(start_height)
    # recursive call goes here
   
    print("\nIt took", steps, "steps to hit the ground.")
    print("Thank you for using the Hailstone Simulator!\n")

