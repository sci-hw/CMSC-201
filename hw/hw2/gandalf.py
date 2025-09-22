"""
File: gandalf.py
Author: Somtochi Izugbara
Date: 9/10/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: Determine the  user's Lord of the Rings character based of their input answers to questions.
"""

if __name__ == "__main__":

    #initial question
    race = input("Which race are you? (human/dwarf/elf/maiar/hobbit) ")

    #human question branch
    if race == "human":
        king_of_gondor = input("Are you the true and rightful King of Gondor? ")
        
        if king_of_gondor == "yes":
            print("You are Aragorn son of Arathorn")
        elif king_of_gondor == "no":
            take_ring = input("Did you try to take the ring from Frodo? ")

            if take_ring == "yes":
                print("You are Boromir, poor guy...")
            elif take_ring == "no":
                print("You are Theoden, propably")

    #dwarf question branch
    elif race == "dwarf":
        print("You are Gimli son of Gloin")

    #elf question branch
    elif race == "elf":
        matrix = input("Were you in the matrix? ")\
        
        if matrix == "yes":
            print("You are Agent Smith, I mean... Elrond")
        elif matrix == "no":
            print("You are Legolas")

    #mai question branch
    elif race == "maiar":
            good_evil = input("Do you end up being good or evil? ")

            if good_evil == "good":
                print("You are Gandalf")
            elif good_evil == "evil":
                forge_one_ring = input("Did you forge the one ring? ")

                if forge_one_ring == "yes":
                    print("You are Sauron")
                elif forge_one_ring == "no":
                    print("You are Saruman")

    #hobbit question branch
    elif race == "hobbit":
        carry_one_ring = input("Do you carry the One Ring? ")

        if carry_one_ring == "yes":
            print("You are Frodo Baggins")
        elif carry_one_ring == "no":
            print("You are either Merry or Pippin.")

    #unrecognized input    
    else:
        print("You are an Orc, sorry about that.")