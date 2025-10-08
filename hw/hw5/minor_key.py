"""
File: minor_key.py
Author: Somtochi Izugbara
Date: 10/8/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: 
"""
MUSICAL_NOTES = ['C', 'D\u266d', 'D', 'E\u266d', 'E', 'F', 'G\u266d', 'G', 'A\u266d', 'A', 'B\u266d', 'B']

def minor(initial):
    key = ''
    key += initial
    
    position = 0
    while initial != MUSICAL_NOTES[position]:
        position += 1

if __name__ == "__main__":
    initial = input('Enter a starting note (C, D flat): ')