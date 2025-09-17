"""
File: leap_year.py
Author: Somtochi Izugbara
Date: 9/10/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: Determines if a given year (as an integer) is a leap year.  
"""

if __name__ == "__main__":
    
    # Get user input
    year = int(input("Enter a year: "))

    # Check if the year is a leap year
    if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
        print("It is a leap year.")
    else:
        print("It is not a leap year.")