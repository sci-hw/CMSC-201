"""
File: red_rover.py
Author: Somtochi Izugbara
Date: 9/29/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: 
"""

if __name__ == "__main__":

    # initial team lists and check to see if game starts
    red_team = []
    blue_team = []
    game_started = False

    
    while not game_started:
        
        #adding names to teams
        red_name = input("Who should we add to the Red team? ")
        if red_name == "begin the game":
            game_started = True
        else:
            red_team.append(red_name)

            blue_name = input("Who should we add to the Blue team? ")
            if blue_name == "begin the game":
                game_started = True
            else:
                blue_team.append(blue_name)

    while len(red_team) > 1 and len(blue_team) > 1:
        
        #red team's turn
        in_team = False
        while not in_team:
            choice1 = input("Who should Red team send over? ")

            if choice1 == "display":
                print(f"The Red Team is composed of:\n{', '.join(red_team)}")

            elif choice1 not in red_team:
                print(f"{choice1} is not on the Red team")

            else:
                in_team = True

        choice2 = input("Did they make it through the line? ")
                
        if choice2 == "no":           
            red_team.remove(choice1)
            blue_team.append(choice1)
            print(f"{choice1} changes to Blue team.")

        else:
            print(f"{choice1} stays on the Red team")

        # blue team's turn   
        in_team = False
        while not in_team:
            choice1 = input("Who should Blue team send over? ")

            if choice1 == "display":
                print(f"The Blue Team is composed of:\n{', '.join(blue_team)}")

            elif choice1 not in blue_team:
                print(f"{choice1} is not on the Blue team")

            else:
                in_team = True

        choice2 = input("Did they make it through the line? ")
        
        print(f"{choice1} stays on the Blue team")
        if choice2 == "no":           
            blue_team.remove(choice1)
            red_team.append(choice1)
            print(f"{choice1} changes to Red team.")
            
        else:
            print(f"{choice1} stays on the Blue team")

    # game winner decision
    if len(blue_team) == 1:
        print("The Red Team has won")

    else:
        print("The Blue Team has won")