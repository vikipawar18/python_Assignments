#Q6: #Write a program that attempts to convert a string into an integer using int(). If the input is
#not a valid integer, handle the ValueError. If the input is an empty string, handle the TypeError.

import sys

try :

    user = input("Enter the number :")

    result = int(user)

    print("The number is :" , result)

except ValueError  as ve :

    print("Error is an :", ve)

except TypeError as te :

    print("Error is :" , te)

finally :

    print("Yes finally done ")

