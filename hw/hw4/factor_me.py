"""
File: factor_me.py
Author: Somtochi Izugbara
Date: 9/29/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: Display the prime factors of a number.
"""

if __name__ == "__main__":
    
    # initial number input
    num = int(input("Enter a number to factor: "))
    # initial empty list of factors
    factors = []
    # list of prime numbers up to 50
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]

    # iterates through each prime in the list and checks if the user input divided by the current prime will have no reminder when divided
    for prime in primes:
        while num % prime == 0:
            factors.append(prime)
            num = num // prime

    # logic deping on the result of iterating though all the primes.
    if len(factors) == 0:
        print("We didn't find any factors")
    elif len(factors) > 0:
        print(f"The factors are: {'*'.join(str(f) for f in factors)}")

    if num > 1:
        print(f"This part of the number couldn't be factored with primes less than 50:  {num}")