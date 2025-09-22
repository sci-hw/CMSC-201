"""
File: robot_test.py
Author: Somtochi Izugbara 
Date: 9/22/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: Use nested if statements to determine if someone is human or robot.
"""

human_or_robot = input("Be you robot, or human? ")

if human_or_robot == "human":
    print("Humans must be destroyed!")

elif human_or_robot == "robot":
    print("Administer the test!")
    preference = input("Which of the following would you prefer?\n\tA cute (puppy)\n\tA (flower) from your sweetie\n\tA large properly formatted (data file).\n")


    if preference == "puppy":
        print("Get the intruder! Get the humanoid!")

    elif preference == "flower":
        print("That is acceptable, pass on mechanical friend.")

    elif preference == "data file":
        print("Very good, you are a robot of some esteeem.")