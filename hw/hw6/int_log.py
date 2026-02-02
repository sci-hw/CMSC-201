"""
File: int_log.py
Author: Somtochi Izugbara
Date: 10/30/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: Asks the user for a base and number and then calculates the number of times the base can be
multiplied by itself until it's greater than the number.  
"""

def int_log(base, number):
    # checks if number is less than the base
    if number < base:
        return 0
    else:
        # to reverse/count how many powers it's required to get to the number, we divide the number by the base
        # adds 1 to act as a couter and keep track of how many times required
        return int_log(base, number / base) + 1

if __name__ == "__main__":
    user_b = int(input("What is the base of the logarithm? "))
    user_n = int(input("What number are we taking the log of? "))
    print(int_log(user_b, user_n))