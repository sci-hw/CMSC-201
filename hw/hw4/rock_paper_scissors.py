"""
File: rock_paper_scissors.py
Author: Somtochi Izugbara
Date: 9/29/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: Uses randomness to play rock paper scissors
"""

# helps pick random choice from list
import sys
from random import choice, seed
seed()

if __name__ == "__main__":
    
    # possible options for the game and user's choice of options
    choices = ["rock", "paper", "scissors"]
    user_choice = input("Enter rock, paper, or scissors to play, stop to end. ")

    #loops and uses logic to determine output based of user input
    while user_choice != "stop":
        computer_choice = choice(choices)

        if user_choice == computer_choice:
            print(f"Both {user_choice} there is a tie")

        elif user_choice == "rock":
            if computer_choice == "scissors":
                print("Rock crushes scissors, you win.")
            else:
                print("Paper covers rock, you lose.")

        elif user_choice == "paper":
            if computer_choice == "rock":
                print("Paper covers rock, you win.")
            else:
                print("Scissors cut paper, you lose.")

        elif user_choice == "scissors":
            if computer_choice == "paper":
                print("Scissors cuts paper, you win.")
            else:
                print("Rock crushes scissors, you lose.")

        else:
            print("You need to select rock, paper or scissors.")
        
        user_choice = input("Enter rock, paper, or scissors to play, stop to end. ")