#get the day of the month from the user
september_day = int(input("What day of September 2023 is it? "))

#figure out the day of the week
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

#figure out the suffix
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