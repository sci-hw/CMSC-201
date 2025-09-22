"""
File: day_of_the_week.py
Author: Somtochi Izugbara
Date: 9/10/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description:
"""

if __name__ == "__main__":

    #get the day of the month from the user
    september_day = int(input("What day of September 2023 is it? "))

    #figure out the day of the week using modulos
    if september_day < 1 or september_day > 30:
        print(f"That day {september_day} is out of range, you must enter a number between 1 and 30")
    else:
        if september_day % 7 == 1:
            day = "Friday"
        elif september_day % 7 == 2:
            day = "Saturday"
        elif september_day % 7 == 3:
            day = "Sunday"
        elif september_day % 7 == 4:
            day = "Monday"
        elif september_day % 7 == 5:
            day = "Tuesday"
        elif september_day % 7 == 6:
            day = "Wednesday"
        elif september_day % 7 == 0:
            day = "Thursday"

        #figure out the suffix using modulos
        if september_day % 10 == 1 and september_day != 11:
            suffix = "st"
        elif september_day % 10 == 2 and september_day != 12:
            suffix = "nd"
        elif september_day % 10 == 3 and september_day != 13:
            suffix = "rd"
        else:
            suffix = "th"

        #print the result
        print(f"September {september_day}{suffix}, 2023 is a {day}.")