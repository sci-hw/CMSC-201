"""
File: marquee.py
Author: Somtochi Izugbara 
Date: 9/29/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: Make a rotaqting string
"""
import time

original_string = input("What text do you want to scroll? ")
original_initial_loop = original_string[1:] + original_string[0]

print("\n" + original_string + "\n")

while (original_string != original_initial_loop):
    print(original_initial_loop + "\n")
    original_initial_loop = original_initial_loop[1:] + original_initial_loop[0]
    time.sleep(0.25)

print(original_string + "\n")
