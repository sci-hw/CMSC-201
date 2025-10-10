"""
File: pascal.py
Author: Somtochi Izugbara
Date: 10/8/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: Generate the next pascal triangle from a user input of integers
"""

def next_level(values):
    # stars list with 1
    new_level = [1]
    # loop through numbers near each other
    for i in range(len(values) - 1):
        # add each pair and put the result in the new list
        new_level.append(values[i] + values[i + 1])

    # ends list with 1
    new_level.append(1)
    return new_level




if __name__ == "__main__":

    # user input
    in_string = input('What values do you want to run next_level on? ')
    # ends asking for input if blank
    while in_string != '':
        values = []
        # splits input string and makes them into integers
        for x in in_string.split():
            values.append(int(x))
        print(next_level(values))
        in_string = input('What values do you want to run next_level on? ')