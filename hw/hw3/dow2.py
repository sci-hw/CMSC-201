"""
File: dow2.py
Author: Somtochi Izugbara
Date: 9/23/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: Uses lists and modulus division to get the numerical date in September 2025
"""

if __name__ == "__main__":
    
    #days of the week and suffixes of numerical days
    days = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thrusday", "Friday", "Saturday"] 

    #user input of numerical day
    day_of_the_month = int(input("What day of the month is it? "))

    #logic to determine day's suffix
    if day_of_the_month % 100 >= 11 and day_of_the_month % 100 <= 13:
        suffix = "th"

    elif day_of_the_month % 10 == 1:
        suffix = "st"
        
    elif day_of_the_month % 10 == 2:
        suffix = "nd"
    
    elif day_of_the_month % 10 == 3:
        suffix = "rd"

    else:
        suffix = "th"



    #logic to find correlating day of the week
    if day_of_the_month % 7 == 0 and day_of_the_month > 0 and day_of_the_month < 31:
        print(f"The {day_of_the_month}{suffix} of September is a {days[0]}")
    
    elif day_of_the_month % 7 == 1 and day_of_the_month > 0 and day_of_the_month < 31:
        print(f"The {day_of_the_month}{suffix} of September is a {days[1]}")

    elif day_of_the_month % 7 == 2 and day_of_the_month > 0 and day_of_the_month < 31:
        print(f"The {day_of_the_month}{suffix} of September is a {days[2]}")

    elif day_of_the_month % 7 == 3 and day_of_the_month > 0 and day_of_the_month < 31:
        print(f"The {day_of_the_month}{suffix} of September is a {days[3]}")

    elif day_of_the_month % 7 == 4 and day_of_the_month > 0 and day_of_the_month < 31:
        print(f"The {day_of_the_month}{suffix} of September is a {days[4]}")

    elif day_of_the_month % 7 == 5 and day_of_the_month > 0 and day_of_the_month < 31:
        print(f"The {day_of_the_month}{suffix} of September is a {days[5]}")

    elif day_of_the_month % 7 == 6 and day_of_the_month > 0 and day_of_the_month < 31:
        print(f"The {day_of_the_month}{suffix} of September is a {days[6]}")
    
    else:
        print(f"That day {day_of_the_month} is out of range you must ender a number between 1 and 30")