"""
File:    family_tree.py
Author:  Somtochi Izugbara
Date:    11/29/2025
Section: 44
E-mail:  sizugba1@umbc.edu
Description: 
"""

def create_new_person(name, person):
    if name in person:
        print("Name already used")
    else:
        person.append(name)
        print(f"{name} has been created.")

if __name__ == '__main__':

    person = []
    family = {}
    commands = input('')
    
    while commands != 'display-people':

        if 'create' in commands:
            name = commands.split()[1]
            create_new_person(name, person)

        commands = input('')

    print(person)