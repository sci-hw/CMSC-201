"""
File: tricky_lock.py
Author: Somtochi Izugbara
Date: 9/10/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: Create a lock that requrires specific guidelines to be followed to be unlocked.
"""

#number guess
first_num = int(input("What is the first number in the combination lock? "))
second_num = int(input("What is the second number in the combination lock? "))
#switch position
first_switch = input("What is the position of the first switch (up/down)? ")
second_switch = input("What is the position of the second switch (up/down)? ")
third_switch = input("What is the position of the third switch (up/down)? ")


if (first_num + second_num == 36) and ((first_switch == "down" and second_switch == "up" and third_switch == "up") or (first_switch == "up" and second_switch == "down" and third_switch == "up") or(first_switch == "up" and second_switch == "up" and third_switch == "down")):
    print("The lock opens, you gain access to the treasure.")
elif first_num + second_num == 36:
    print("The lock clanks but does not open.")
elif (first_switch == "down" and second_switch == "up" and third_switch == "up") or (first_switch == "up" and second_switch == "down" and third_switch == "up") or(first_switch == "up" and second_switch == "up" and third_switch == "down"):
    print("The lock clanks but does not open.")
else:
    print("The lock does not even budge, try again.")