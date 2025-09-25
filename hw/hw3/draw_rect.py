"""
File: draw_rect.py
Author: Somtochi Izugbara
Date: 9/23/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: Take a height and width dimension and turn it into a rectangle
"""

if __name__ == "__main__":

    #get user height and width
    height = int(input("What is the height of the rectangle? "))
    width = int(input("What is the width of the rectangle? "))

    #top on the rectangle
    print("*" * width)

    #middle of the rectangle
    for num in range(height - 2):
        print(f"*{' ' * (width - 2)}*")
    
    #bottom of the rectangle
    print("*" * width)