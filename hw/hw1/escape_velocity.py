"""
File: escape_velocity.py
Author: Somtochi Izugbara 
Date: 9/10/2025
Section: 44
E-mail: sizugba1@umbc.edu
Description: The goal for this code is to calculate the velocity required to escape the gravitational pull of an object, starting at a specific radius.
"""
#inputs
initial_body = input("Where are we escaping from? ")
m_coefficient = float(input("From the scientific notation, what is the coefficient of the mass of the object in kg? "))
m_exponent = int(input("From the scientific notation, what is the exponent of the mass? "))
r_coefficient = float(input("From the scientific notation, what is the coefficient of the radius in meters? "))
r_exponent = int(input("From the scientific notation, what is the exponent of the radius? "))

#calculations
mass = m_coefficient * 10 ** (m_exponent)
r = r_coefficient * 10 ** (r_exponent)

escape_velocity = round((((2 * (6.67 * 10 ** (-11)) * mass )/r) ** 0.5), 3)

print("The escape velocity required for", initial_body, "is", escape_velocity, "m/s")