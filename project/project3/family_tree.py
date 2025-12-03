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

def ancestor(ancestor, person):
    great = "great "
    generations = 0
    
    mother = family[person]["Mother"]
    father = family[person]["Father"]

    if mother == ancestor or father == ancestor:
        return result
    elif father == ancestor:
        print
    
    return ancestor(mother, ancestor), ancestor(father, ancestor)

#def descendant(descendant, person):

def display_people(family):
    for member in family:
        print(f'{member}\n    Mother: {family[member]["Mother"]}, Father: {family[member]["Father"]}\n    Children: {", ".join(family[member]["Children"])}')

def display_person(family, person):
    print(f'{person}\n    Mother: {family[person]["Mother"]}, Father: {family[person]["Father"]}\n    Children: {", ".join(family[person]["Children"])}')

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
        elif 'set-father' in commands:
            target = commands.split()[1]
            dad = commands.split()[2]
            father(target, dad, people)

        commands = input('>> ')

    for member in family:
        for relative in family[member]:
            if relative != "Children":
                if not family[member][relative]:
                    family[member][relative] = "None Listed"

    display_people(family)

    while commands != 'exit':
        if 'display-person' in commands:
            name = commands.split()[1]
            display_person(family, name)
        elif 'is-ancestor' in commands:
            target = commands.split()[1]
            check = commands.split()[2]
            display_person(target, check)

        commands = input('>> ')