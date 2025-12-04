"""
File:    family_tree.py
Author:  Somtochi Izugbara
Date:    11/29/2025
Section: 44
E-mail:  sizugba1@umbc.edu
Description: User can create a family tree and display the whole tree, or see descendants/ancestors of a chosen people.
"""

def create_new_person(name, person):
    if name in people:
        print("Name already used")
    else:
        person.append(name)
        family[name] = {"Mother": None, "Father": None, "Children": []}
        print(f"{name} has been created.")

def mother(person, mom, people):
    if person in people and mom in people:
        family[person]["Mother"] = mom
        family[mom]["Children"].append(person)
    else:
        print("Someone listed is not in the family")

def father(person, dad, people):
    if person in people and dad in people:
        family[person]["Father"] = dad
        family[dad]["Children"].append(person)
    else:
        print("Someone listed is not in the family")

def is_ancestor(ancestor, person, initial=True):
    greats = "great-"
    
    mother = family[person]["Mother"]
    father = family[person]["Father"]

    # if they are direct prents/base case
    if mother == ancestor:
        if initial:
            print(f"This is {person}'s mother.")
        return 1

    if father == ancestor:
        if initial:
            print(f"This is {person}'s father.")
        return 1

    # if the ancestor isn't their direct parent, recursively goes back in the family tree
    if mother != "None Listed" and mother in family:
        generation = is_ancestor(ancestor, mother, initial=False)
        if generation:
            if initial:
                if generation == 1:
                    print(f"This is {person}'s grandparent.")
                else:
                    label = (generation - 1) * greats
                    print(f"This is {person}'s {label}grandparent.")
            return generation + 1
        
    if father != "None Listed" and father in family:
        generation = is_ancestor(ancestor, father, initial=False)
        if generation:
            if initial:
                if generation == 1:
                    print(f"This is {person}'s grandparent.")
                else:
                    label = (generation - 1) * greats
                    print(f"This is {person}'s {label}grandparent.")
            return generation + 1

    if initial:
        print(f"{ancestor} is not {person}'s ancestor")

    return False

def is_descendant(ancestor, person, family, initial=True):
    greats = "great-"
    
    mother = family[person]["Mother"]
    father = family[person]["Father"]

    # if they are direct prents
    if mother == descendant:
        if initial:
            print(f"This is {person}'s mother.")
        return 1

    if father == descendant:
        if initial:
            print(f"This is {person}'s father.")
        return 1

    if mother != "None Listed" and mother in family:
        generation = is_descendant(descendant, mother, initial=False)
        if generation:
            if initial:
                print(f"This is {person}'s child.")
            return 1

        generation = is_descendant(ancestor, child, family, initial=False)

        if generation:
            if initial:
                if generation == 1:
                    label = "child"
                elif generation == 2:
                    label = "grandchild"
                else:
                    label = greats * (generation - 2) + "grandchild"

                print(f"This is {person}'s {label}.")

            return generation + 1

    if initial:
        print(f"{ancestor} is not {person}'s descendant.")
    return False

def get_children(person, family):
    kids = []
    for child in family:
        if family[child]["Mother"] == person or family[child]["Father"] == person:
            kids.append(child)
    return kids

def display_people(family):
    for member in family:
        print(f'{member}\n    Mother: {family[member]["Mother"]}, Father: {family[member]["Father"]}\n    Children: {", ".join(family[member]["Children"])}')

def display_person(family, person):
    print(f'{person}\n    Mother: {family[person]["Mother"]}, Father: {family[person]["Father"]}\n    Children: {", ".join(family[person]["Children"])}')

if __name__ == '__main__':

    people = []
    family = {}
    commands = input('>> ')

    while commands != 'exit':
        if 'create' in commands:
            name = commands.split()[1]
            create_new_person(name, people)

        elif 'set-mother' in commands:
            target = commands.split()[1]
            mom = commands.split()[2]
            mother(target, mom, people)

        elif 'set-father' in commands:
            target = commands.split()[1]
            dad = commands.split()[2]
            father(target, dad, people)

        elif 'is-ancestor' in commands:
            target = commands.split()[1]
            check = commands.split()[2]
            is_ancestor(target, check)

        elif 'is-descendant' in commands:
            target = commands.split()[1]
            check = commands.split()[2]
            is_descendant(target, check, family)
        
        elif 'display-person' in commands:
            name = commands.split()[1]
            display_person(family, name)

        elif 'display-people' in commands:
            for member in family:
                for relative in family[member]:
                    if relative != "Children":
                        if not family[member][relative]:
                            family[member][relative] = "None Listed"
            display_people(family)

        commands = input('>> ')