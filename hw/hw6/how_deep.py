"""
File: how_deep.py
Author: Somtochi Izugbara
Date: 10/30/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: 
"""

def how_deep(list_struct):
    deepest = 0
    if not list_struct:
        return 1
    else:
        for item in list_struct:
            depth = how_deep(item)
            if depth > deepest:
                deepest = depth
        return deepest + 1
        

if __name__ == "__main__":
    print(how_deep([[[], [], [], [[[]]]], []]))
    print(how_deep([]))
    print(how_deep([[], []]))
    print(how_deep([[[]], [], [[]], [[[]]]]))
    print(how_deep([[[[], [[]], [[[]]], [[[[]]]]]]]))
    print(how_deep([[[], []], [], [[], []]]))