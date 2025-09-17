"""
File: tricky_lock.py
Author: Somtochi Izugbara
Date: 9/10/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: Create a lock that requrires specific guidelines to be followed to be unlocked.
"""

if __name__ == "__main__":

    #number guess
    first_num = int(input("What is the first number in the combination lock? "))
    second_num = int(input("What is the second number in the combination lock? "))

    #switch position
    first_switch = input("What is the position of the first switch (up/down)? ")
    second_switch = input("What is the position of the second switch (up/down)? ")
    third_switch = input("What is the position of the third switch (up/down)? ")

    #count how many switches are down
    down = 0

    if first_switch == "down":
        down += 1
    if second_switch == "down":
        down += 1 
    if third_switch == "down":
        down += 1

    #logic to determine if the lock opens
    if (first_num + second_num) == 36 and down == 1:
        print("The lock opens, you gain access to the treasure.")
    elif (first_num + second_num) == 36 or down == 1:
        print("The lock clanks but does not open.")
    else:
        print("The lock does not even budge, try again.")