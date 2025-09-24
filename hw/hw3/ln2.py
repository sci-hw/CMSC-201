"""
File: ln2.py
Author: Somtochi Izugbara
Date: 9/23/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: Use taylor series to calculate ln(2) with an n amount of inputs
"""

if __name__ == "__main__":

    #inital value for counter
    ln2 = 0

    #user input of how many iterations
    n = int(input("How many terms do you want to calculate? "))

    #loops through each integer unto n, adds them, and stores it
    for num in range(1, n+1):
        ln2_iteration = ((-1)**(num+1))/num
        ln2 += ln2_iteration

    #final sum of approximated ln2
    print(f"The approximation of ln(2) for {n} terms is {ln2}")


