"""
File: icecream.py
Author: Somtochi Izugbara 
Date: 9/15/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: The goal for this code is to take a list of ice cream flavors, and ice cream toppings, and state which ice cream is best with each topping.
"""

#list of flavors and toppings
ice_cream_flavors = ["vanilla", "strawberry", "chocolate"]
ice_cream_toppings = ["caramel", "marshmallows", "gummi bears"]

#loop
for flavor in ice_cream_flavors:
    for topping in ice_cream_toppings:
        if flavor == "strawberry":
            print(flavor, "is fine on its own!")
            break
        else:
            print(flavor, "is tasty with", topping)
