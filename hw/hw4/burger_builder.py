"""
File: burger_builder.py
Author: Somtochi Izugbara
Date: 9/29/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: Take user input for a burger's ingredients and displays the final product.
"""

if __name__ == "__main__":
    
    # user input for what to add
    burger_start = input("What do you want to add? ")
    # initial empty variables and list
    ingredient_list = []
    burger = 0
    cheese = 0
    ingredients = " "

    #checks if user begins input with "bottom bun"
    while burger_start != "bottom bun":
        print("You must start with the bottom bun!")
        burger_start = input("What do you want to add? ")

    #inputs ingredients into list under conditions: ingredient isn't a duplicate, and ingredient is not the top bun, burger, or cheese
    while ingredients != "top bun":
        ingredients = input("What do you want to add? ")
        if ingredients != "burger" and ingredients != "cheese" and ingredients != "top bun":
            if ingredients not in ingredient_list:
                ingredient_list.append(ingredients)

        #couts how many times cheese and burger have been inputted
        elif ingredients == "cheese":
            cheese += 1
        elif ingredients == "burger":
            burger += 1
    
    #logic to display burger based of previous user inputs
    if len(ingredient_list) > 0 and cheese > 0:
        print(f"You have created a {burger}-cheeseburger with the condiments: {', '.join(ingredient_list)}")
    
    elif len(ingredient_list) > 0 and burger > 0:
        print(f"You have created a {burger}-hamburger with the condiments: {', '.join(ingredient_list)}")

    elif len(ingredient_list) == 0 and cheese > 0:
        print(f"You have created a {burger}-cheeseburger with the condiments: No Condiments")
        
    elif len(ingredient_list) == 0 and burger > 0:
        print(f"You have created a {burger}-hamburger with the condiments: No Condiments")