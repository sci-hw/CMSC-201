"""
File:    family_tree.py
Author:  Somtochi Izugbara
Date:    11/29/2025
Section: 44
E-mail:  sizugba1@umbc.edu
Description: 
"""
if __name__ == '__main__':

    person = []
    family = {}

    commands = input('')
    while 'display-people' not in commands:
        if 'create' in commands:
            name = commands.split()[1]
            person.append(name)
            print(f"{name} has been created.")
        commands = input('')
    print(person)