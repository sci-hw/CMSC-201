"""
File: minor_key.py
Author: Somtochi Izugbara
Date: 10/8/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: Generate the minor scale of an inital note
"""
MUSICAL_NOTES = ['C', 'D\u266d', 'D', 'E\u266d', 'E', 'F', 'G\u266d', 'G', 'A\u266d', 'A', 'B\u266d', 'B']
STEPS = [2, 1, 2, 2, 1, 3, 1]

def minor(initial):
    key = ''
    position = 0

    if 'flat' in initial:
        initial = initial[0] + '\u266d'
    else:
        initial = initial[0]

    while initial != MUSICAL_NOTES[position]:
        position += 1

    key += MUSICAL_NOTES[position]
    minor_scale = key + " " 

    for step in STEPS:
        position = (position + step) % len(MUSICAL_NOTES)
        minor_scale += (MUSICAL_NOTES[position] + " ")

    return minor_scale
    
if __name__ == "__main__":

    initial = input('Enter a starting note (C, D flat): ')

    while initial != 'quit':

        if 'flat' in initial:
            test_note = initial[0] + '\u266d'
        else:
            test_note = initial[0]

        while test_note not in MUSICAL_NOTES and initial != 'quit':
            print(f'There is no starting note {test_note}')
            initial = input('Enter a starting note (C, D flat): ')
            if initial != 'quit':
                if 'flat' in initial:
                    test_note = initial[0] + '\u266d'
                else:
                    test_note = initial[0]

        if initial != 'quit' and test_note in MUSICAL_NOTES:
            print(minor(initial))
            initial = input('Enter a starting note (C, D flat): ')