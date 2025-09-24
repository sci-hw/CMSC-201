"""
File: list_merge.py
Author: Somtochi Izugbara
Date: 9/23/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: Program creats two lists and then merges them
"""

if __name__ == "__main__":
    
    #initial empty lists
    first_lst = []
    second_lst = []
    merged_lst = []

    #asks user how many elements each list should have
    lst_counter = int(input("How  many elements do you want in each list? "))

    #user input for first list based of how many elements
    for num in range(lst_counter):
        lst_input = str(input("What do you want to put in the first list? "))
        first_lst.append(lst_input)

    #user input for first list based of how many elements
    for num in range(lst_counter):
        lst_input = str(input("What do you want to put in the second list? "))
        second_lst.append(lst_input)

    #prints first and second new lists
    print(f"The first list is: {first_lst}")
    print(f"The second list isL {second_lst}")

    #merges both lists
    for num in range(lst_counter):
        merged_lst.append(first_lst[num])
        merged_lst.append(second_lst[num])

    #prints merged list
    print(f"The merged list is: {merged_lst}")