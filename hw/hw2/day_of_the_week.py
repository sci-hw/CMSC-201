"""
File: day_of_the_week.py
Author: Somtochi Izugbara
Date: 9/10/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description:
"""

september_day = int(input("What day of September 2023 is it? "))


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

if september_day % 21 == 1 or september_day % 21 == 0:
    suffix = "st"
elif september_day % 22 == 2 or september_day % 22 == 0:
    suffix = "nd"
elif september_day % 23 == 3 or september_day % 23 == 0:
    suffix = "rd"
else:
    suffix = "th"

print(f"September {september_day}{suffix}, 2023 is a {day}.")