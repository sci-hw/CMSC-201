"""
File: exceed_gauss.py
Author: Somtochi Izugbara
Date: 9/29/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: Exceeds the number that you input by calculating the Gauss Sum until the total value exceeds the inputted number. 
"""

if __name__ == "__main__":
    
    # initial values
    max_guass = 0
    iterations = 0
    add = 0

    # user input for number to test
    gauss_num = int(input("What number do you want to test? "))

    #adds n + 1 starting from 0 until the number is greater than or equal to the user's tested number
    while gauss_num > max_guass:
        add += 1
        iterations += 1
        max_guass += add

    # final result showcasing the amount of iterations, the guass sum, and the user's tested number
    print(f"After {iterations} iterations, the gauss sum is {max_guass} which exceeds (or is equal to) the number {gauss_num}")