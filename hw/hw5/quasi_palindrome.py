"""
File: quasi_palindrome.py
Author: Somtochi Izugbara
Date: 10/8/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: Checks if a word is a quasi-palindrome; optionally with an error limit
"""

def quasi_palindrome(word, errors):
    # puts the word's letters in a list
    initial = []
    for i in range(len(word)):
        initial.append(word[i])
    
    # puts the reversed word's letters in a list
    reversed = []
    for i in range(len(word) -1, -1, -1):
        reversed.append(word[i])

    # compares the initial and reversed lists half way through and adds the amount of errors
    # i got half way or else they'll check letters they already have checked
    error_check = 0
    for i in range(len(initial) // 2):
        if initial[i] != reversed[i]:
            error_check += 1

    # prints output if quasi-palindrome was allowed with that amount of errors
    if error_check <= errors:
        print(f'It was a {errors}-quasi-palindrome!')
    else:
        print(f'It was not a {errors}-quasi-palindrome!')


if __name__ == "__main__":
    # user input of parameters
    word = input('What word do you want to check? ')

    # stops if user input is quit
    while word != 'quit':
        errors = int(input('How many errors do you want to allow? '))
        # calls function
        quasi_palindrome(word, errors)
   