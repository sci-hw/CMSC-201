"""
File: derangements.py
Author: Somtochi Izugbara
Date: 10/30/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: Use an equation for derangements
"""

def derangement(n):
    if n == 0:
        return 1
    else:
        return (((n) * derangement(n - 1)) + (-1) ** n)

if __name__ == "__main__":
    for i in range(20):
       print(i, derangement(i))