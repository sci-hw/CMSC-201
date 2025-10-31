"""
File: ab_greater.py
Author: Somtochi Izugbara
Date: 10/30/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: 
"""

def ab_greater(n, k=0, current=''):
    if n == 0:
        if k > 0:
            print(current)
        return
        
    ab_greater(n - 1, k + 1, current + 'a')
    ab_greater(n - 1, k - 1, current + 'b')


if __name__ == "__main__":
    lenght = int(input('What length do you want to run? '))
    
    ab_greater(lenght)