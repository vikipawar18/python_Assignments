# Q12: Write a python program to raise a TypeError if x is not an integer:

import sys 

x = input("Enter the number you want :") # Take input as string 

if not isinstance(x , int) :

    raise TypeError("x is not an integer")

print("You enterd a valid integer : " , x)

