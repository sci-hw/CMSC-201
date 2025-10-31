"""
File: int_log.py
Author: Somtochi Izugbara
Date: 10/30/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: 
"""

def int_log(base, number):
    if number < base:
        return 0
    else:
        return int_log(base, number / base) + 1

if __name__ == "__main__":
    user_b = int(input("What is the base of the logarithm? "))
    user_n = int(input("What number are we taking the log of? "))
    print(int_log(user_b, user_n))