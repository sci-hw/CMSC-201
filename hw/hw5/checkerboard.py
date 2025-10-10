"""
File: checkerboard.py
Author: Somtochi Izugbara
Date: 10/8/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: Make a checkerboard based of an inputted size, and two different symbols
"""

def checkerboard(size, symbol_1, symbol_2):
    pattern = ''
    # adds letters in a patter depending interation of size into varibale pattern
    for column in range(size):
        for row in range(size):
            if row % 2 == 0:
                if column % 2 == 0:
                    pattern = pattern + symbol_1
                else:
                    pattern = pattern + symbol_2

            else:
                if column % 2 == 0:
                    pattern = pattern + symbol_2
                else:
                    pattern = pattern + symbol_1
        pattern = pattern + '\n'
    return pattern
        
        
        

if __name__ == "__main__":
    # user input
    size = int(input('What size do you want? '))
    symbols = input('What symbols do you want? ')
    # assigns which symbol is which for user input
    symbol_1 = symbols[0]
    symbol_2 = symbols[-1]

    print(checkerboard(size, symbol_1, symbol_2)) 