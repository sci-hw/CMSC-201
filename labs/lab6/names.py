""""
File: names.py
Author: Somtochi Izugbare
Date:         10/13/2025
Section:      44
E-mail:       ym35381@umbc.edu
Description:  Creates 3 different funtions and calls them for specific uses, even using a function itself as a parameter
"""


def sum_list(numbers):
    """
    Sums a list of integers
    :param numbers: a list of integers
    :return: the sum of the integers in numbers
    """
    total = 0
    for num in numbers:
        total += num

    return total

def get_string_lengths(strings):
    """
    Given a list of strings, return a list of integers representing
    the lengths of the input strings
    :param strings: a list of strings
    :return: a list of integers representing the lengths of the input strings
    """
    string_lenghts = []
    for letters in strings:
        count = 0
        for i in range(len(letters)):
            count += 1
        string_lenghts.append(count)

    return string_lenghts



def get_names():
    """
    Asks the user for a list of names
    :return: a list of strings for the names the user entered
    """
    names = []
    ask_names = input('Enter a name: ')

    while ask_names != 'quit':
        names.append(ask_names)
        ask_names = input('Enter a name: ')

    return names


if __name__ == '__main__':
    kitties = [
        "Jules",
        "Stubby",
        "Tybalt",
        "Scooter",
        "KC",
        "Garfield",
        "Bucky"
    ]

    # print the sum of the lengths of the strings in kitties
    print(sum_list(get_string_lengths(kitties)))

    puppers = [
        "Charlie",
        "Chuck",
        "Chuckadero",
        "Char",
        "Charmander",
        "Charles, Lord of Hearts, King of Snuggles"
    ]

    # prints the sum of the lengths of the strings in puppers
    print(sum_list(get_string_lengths(puppers)))


    # gets names from the user and reports how many letters are in all the names
    print(get_string_lengths(get_names()))