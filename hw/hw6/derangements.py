"""
File: derangements.py
Author: Somtochi Izugbara
Date: 10/30/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: Use an equation for derangements of a set of elements and calculate the number of ways to rearrange them so that
elements aren't in their fixed positions
"""

def derangement(n):
    # base case: when range is 0 automatically set it to 1 so that the equation can work
    # the equation needs a previous answer to continue
    if n == 0:
        return 1
    else:
        # equation for derangement
        return (((n) * derangement(n - 1)) + (-1) ** n)

if __name__ == "__main__":
    # range 0 to 19 derangements  
    for i in range(20):
       print(i, derangement(i))