"""
File: lock_and_key.py
Author: Somtochi Izugbara
Date: 10/8/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: Check if a key's cut and lock's pinning with a minimum threshold for the number 6 will be enough the unlock a lock
"""

def lock_and_key(key_cuts, lock_pinning, minimum):
    # chechs if both lists are the same lenght
    if len(key_cuts) != len(lock_pinning):
        return False
    
    else:
        for i in range(len(key_cuts)):
            # compare each value in each list to see if they meet conditions
            c = key_cuts[i]
            p = lock_pinning[i]

            total = c+p

            if (total <= 6 - minimum) or (total >= 6 + minimum):
                return False
    return True

    

if __name__ == "__main__":
    # example outputs
    if lock_and_key([2.1, 3.5, 2.7], [4.1, 2.5, 3.2], 0.25):
        print('Unlocked')
    else:
        print('Still Locked')

    if lock_and_key([2.1, 3.5, 2.7, 1.7], [4.1, 2.5, 3.2], 0.25):
        print('Unlocked')
    else:
        print('Still Locked')

    if lock_and_key([2.1, 3.5, 2.7, 1.7], [4.1, 2.5, 3.2, 3.2], 0.25):
        print('Unlocked')
    else:
        print('Still Locked')