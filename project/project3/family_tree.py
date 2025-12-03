"""
File:    family_tree.py
Author:  Somtochi Izugbara
Date:    11/29/2025
Section: 44
E-mail:  sizugba1@umbc.edu
Description: 
"""

def mother(person, mom, people):
    if person in people and mom in people:
        family[person]["mother"] = mom
    else:
        print("Someone listed is not in the family")

def create_new_person(name, person):
    if name in people:
        print("Name already used")
    else:
        person.append(name)
        family[name] = {}
        print(f"{name} has been created.")


if __name__ == '__main__':

    people = []
    family = {}
    commands = input('>> ')

    while commands != 'display-people':
        if 'create' in commands:
            name = commands.split()[1]
            create_new_person(name, people)
        elif 'set-mother' in commands:
            target = commands.split()[1]
            mom = commands.split()[2]
            mother(target, mom, people)
        print(people)
        commands = input('>> ')
    print(family)
