"""
File: burger_builder.py
Author: Somtochi Izugbara
Date: 9/29/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: 
"""

if __name__ == "__main__":
    
    burger_start = input("What do you want to add? ")
    cheese = 0
    addons = []
    addons_decision = ""
    burger_end = ""

    while burger_start != "bottom bun":
        print("You must start with the bottom bun!")
        burger_start = input("What do you want to add? ")

    while burger_end != "top bun":
        addon_decision = input
        addons.append(input("What do you want to add? "))