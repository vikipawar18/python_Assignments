
# Q11: Write a python program to raise an error and stop the program if x is lower than 0.

import sys

x = int(input("Enter the number you want :"))

if x <= 0 :

    raise ValueError("x is not positive number ")

print("You eneterd number is valid : " , x)

