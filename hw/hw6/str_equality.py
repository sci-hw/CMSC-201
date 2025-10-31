"""
File: str_equality.py
Author: Somtochi Izugbara
Date: 10/30/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: Tests to see if two strings are equal 
"""

def string_equality(a_string, b_string):
    # first base case
    # if strings aren't equal in lenght, return False
    if len(a_string) != len(b_string):
        return False
    
    # second base case
    # stops when len of a string is 0
    # return True because all other letters were the same
    if len(a_string) == 0:
        return True
    
    # third base case
    # if a new letter isn't the same for both strings, returns False
    if a_string[0] != b_string[0]:
        return False
    
    else:
        # recursively goes through each letter by slicing the previous index
        return string_equality(a_string[1:], b_string[1:])
    

if __name__ == "__main__":
    first_string = input('Enter a first string: ')
    second_string = input('Enter a second string: ')
    while first_string != 'quit' and second_string != 'quit':
        print(string_equality(first_string, second_string))
        first_string = input('Enter a first string: ')
        second_string = input('Enter a second string: ')