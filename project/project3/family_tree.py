"""
File:    family_tree.py
Author:  Somtochi Izugbara
Date:    11/29/2025
Section: 44
E-mail:  sizugba1@umbc.edu
Description: User can create a family tree and display the whole tree, see descendants/ancestors of a chosen people, and save or load families.
"""

def create_new_person(name):
    """
    A function that create and adds a new person to the family
    :param name: the name of the person being created
    """
    if name in people:
        print("Name already used")
    else:
        people.append(name)
        family[name] = {"Mother": None, "Father": None, "Children": []}
        print(f"{name} has been created.")

def mother(person, mom):
    """
    A function that assigns a mother to a person in the family
    :param person: the child of the mother
    :param mom: the actual mother
    """
    if person in people and mom in people:
        family[person]["Mother"] = mom
        family[mom]["Children"].append(person)
    else:
        print("Someone listed is not in the family")

def father(person, dad):
    """
    A function that assigns a father to a person in the family
    :param person: the child of the mother
    :param dad: the actual father
    """
    if person in people and dad in people:
        family[person]["Father"] = dad
        family[dad]["Children"].append(person)
    else:
        print("Someone listed is not in the family")

def is_ancestor(ancestor, person, initial=True):
    """
    A function that checks if someone is an ancestor of another person in the family
    :param ancestor: the person we are checking for
    :param person: the person whose family tree we search
    :param initial=True: True if their ancestor is directly their parent
    :return: when we return 1 or generation + 1, we add a generation, when we rerturn False, they aren't ancestors
    """
    # uses if ancestor is many generations away
    greats = "great-"
    
    mother = family[person]["Mother"]
    father = family[person]["Father"]

    # if they are direct parents
    if mother == ancestor:
        if initial:
            print(f"This is {person}'s mother.")
        return 1

    # if they are direct parents
    if father == ancestor:
        if initial:
            print(f"This is {person}'s father.")
        return 1

    # recursively replaces the ancestor check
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

    # recursively replaces the ancestor check 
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

    # runs if the others fail
    if initial:
        print(f"{ancestor} is not {person}'s ancestor")

    return False

def is_descendant(ancestor, person, initial=True):
    """
    A function that checks if someone is an ancestor of another person in the family
    :param ancestor: the person we are searching for (possible descendant)
    :param person: the person whose children we look through
    :param initial=True: True if their descendant is directly their child
    :return: when we return 1 or generation + 1, we add a generation, when we rerturn False, they aren't descendants
    """
    # uses if descendant is many generations away
    greats = "great-"
    # uses helper function to check for descendants
    child_check = get_children(person)
    for child in child_check:
        if child == ancestor:
            if initial:
                print(f"This is {person}'s child.")
            return 1

        # recursively replaces the ancestor check
        generation = is_descendant(ancestor, child, initial=False)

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

    # runs if the others fail
    if initial:
        print(f"{ancestor} is not {person}'s descendant.")
    return False

def get_children(person):
    """
    A helper function for is_descendant that gets a person's kids on each recursion
    :param person: the person whose children we look through
    :return: the list of kids
    """
    kids = []
    for child in family:
        if family[child]["Mother"] == person or family[child]["Father"] == person:
            kids.append(child)
    return kids

def display_people():
    """
    A fucntion that shows the whole family tree
    :return: organized string of the family
    """
    result = ""
    for member in family:
        line = (f'{member}\n    Mother: {family[member]["Mother"]}, Father: {family[member]["Father"]}\n    Children: {", ".join(family[member]["Children"])}\n')
        result += line
    return result

def display_person(person):
    """
    A function that shows a certain person's details in the family tree
    :param person: chosen person to display their details
    """
    print(f'{person}\n    Mother: {family[person]["Mother"]}, Father: {family[person]["Father"]}\n    Children: {", ".join(family[person]["Children"])}')

def save_people(filename):
    """
    A function that saves the current family
    Names are separated with "|" and children are separated with "/"
    :param filename: the name of the file being saved
    """
    with open(filename, "w") as file:
        for person in family:
            mother = family[person]["Mother"]
            father = family[person]["Father"]
            children = "/".join(family[person]["Children"])

            line = f"{person}|{mother}|{father}|{children}\n"
            file.write(line)

def load_people(filename):
    """
    A function that loads a family from a file
    :param filename: the name of the file being loaded
    """
    with open(filename, "r") as file:
        for line in file:
            lineage = line.strip().split("|")

            person = lineage[0]
            mother = lineage[1]
            father = lineage[2]
            children_save = lineage[3]

            if children_save:
                children = children_save.split("/")
            else:
                children = []

            family[person] = {"Mother": mother, "Father": father, "Children": children}

if __name__ == '__main__':

    # people is used to add people and check if someone is already in
    # family is used to format the family
    people = []
    family = {}
    commands = input('>> ')

    # each command activates a separate function, until the user says exit
    while commands != 'exit':
        if 'create' in commands:
            name = commands.split()[1]
            create_new_person(name)

        elif 'set-mother' in commands:
            target = commands.split()[1]
            mom = commands.split()[2]
            mother(target, mom)

        elif 'set-father' in commands:
            target = commands.split()[1]
            dad = commands.split()[2]
            father(target, dad)

        elif 'is-ancestor' in commands:
            target = commands.split()[1]
            check = commands.split()[2]
            is_ancestor(target, check)

        elif 'is-descendant' in commands:
            target = commands.split()[1]
            check = commands.split()[2]
            is_descendant(target, check)
        
        elif 'display-person' in commands:
            name = commands.split()[1]
            display_person(name)

        elif 'display-people' in commands:
            for member in family:
                for relative in family[member]:
                    if relative != "Children":
                        if not family[member][relative]:
                            family[member][relative] = "None Listed"
            print(display_people())

        elif 'save' in commands:
            filename = commands.split()[1]
            save_people(filename)

        elif 'load' in commands:
            filename = commands.split()[1]
            load_people(filename)

        commands = input('>> ')