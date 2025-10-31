"""
File: ab_greater.py
Author: Somtochi Izugbara
Date: 10/30/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: Prints out all of the strings of a's and b's of a user lenght so that the number of a's are greater to the number of b's
"""

def ab_greater(n, k=0, current=''):
    
    if n == 0:
        # change == to > because when we add an a, k goes up by one, and vice verse for b
        # in every possiblity where we add an amount of a and b with a given lenght, the ones that have more a's will stay because k would be greater than 0
        if k > 0:
            print(current)
        return
        
    ab_greater(n - 1, k + 1, current + 'a')
    ab_greater(n - 1, k - 1, current + 'b')


if __name__ == "__main__":
    lenght = int(input('What length do you want to run? '))
    ab_greater(lenght)