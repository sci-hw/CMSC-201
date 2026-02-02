"""
File: how_deep.py
Author: Somtochi Izugbara
Date: 10/30/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: Calculate the depth of these lists
"""
import random


def make_list_structure(max_depth, p=.8):
   if max_depth and random.random() < p:
       new_list = []
       for i in range(5):
           sub_list = make_list_structure(max_depth - 1, p * .9)
           if sub_list is not None:
               new_list.append(sub_list)
       return new_list

   return None


def how_deep(list_struct):
    #calculates the deepness
    deepest = 0
    # if the list is empty, automatically returns one
    if not list_struct:
        return 1
    else:
        # loops through each depth in the list
        for item in list_struct:
            # goes into another list after recalling the function
            depth = how_deep(item)
            # replaces depth with deepest if the list gets deeper
            if depth > deepest:
                deepest = depth
        # adds one to deepest to account for the outside list
        return deepest + 1
        

if __name__ == "__main__":
    print(how_deep([[[], [], [], [[[]]]], []]))
    print(how_deep([]))
    print(how_deep([[], []]))
    print(how_deep([[[]], [], [[]], [[[]]]]))
    print(how_deep([[[[], [[]], [[[]]], [[[[]]]]]]]))
    print(how_deep([[[], []], [], [[], []]]))

    # 5 new test cases using the make_list_structure funtion
    for i in range(5):
        random_list = make_list_structure(10)
        print(how_deep(random_list))