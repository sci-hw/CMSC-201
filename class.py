september_day = int(input("What day of September 2023 is it? "))

# figure out the suffix
if 11 <= september_day % 100 <= 13:   # special case for 11th, 12th, 13th
    suffix = "th"
elif september_day % 10 == 1:
    suffix = "st"
elif september_day % 10 == 2:
    suffix = "nd"
elif september_day % 10 == 3:
    suffix = "rd"
else:
    suffix = "th"

print(f"September {september_day}{suffix}")
