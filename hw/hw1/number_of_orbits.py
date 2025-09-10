"""
File: number_of_orbits.py
Author: Somtochi Izugbara 
Date: 9/10/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: The goal for this code is to calculate the number of orbits an object makes around earth .
"""
#constants
mu = (6.6743 * 5.97219) * pow(10, 13)
pi = 3.1415927                       
r_earth = 6371000  

#inputs and initial calculations
r = (r_earth + int(input("Enter the altitude of the object in kilometers: ")) * 1000)
t = int(input("Enter the time in minutes: "))

orbital_speed = (mu / r) ** 0.5
circumference = 2 * pi * r
orbital_t = (circumference / orbital_speed) / 60

#number of orbits calculation and orbital time
orbits = ((t * 60) * (orbital_speed)) / (circumference)

print("\nThe orbital speed is", orbital_speed, "m/s and the circumference of the orbit is", circumference, "m.")
print("Each orbit takes", orbital_t, "minutes and the number of orbits is", str(orbits) + ".")