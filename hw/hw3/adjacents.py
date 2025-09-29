"""
File: adjacents.py
Author: Somtochi Izugbara
Date: 9/23/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: Check if the characters of a string, separated by a chosen distance k, are the same.
"""

if __name__ == "__main__":
    
    #initial counter for amount of adjacents
    total_adj = 0
    #string input
    string = input("Enter a string to check for k-adjacents: ")
    #how make spaces inbetween each character of a string to check if they're the same
    k_adj = int(input("What is the jump distance k? "))

    #checks if k-adjacent characters are the same and adds them to counter
    for char in range(len(string) - k_adj):
        if string[char] == string[char + k_adj]:
            total_adj += 1

    #print amount of k-adjacents
    print(f"The number of {k_adj}-adjacents is {total_adj}")