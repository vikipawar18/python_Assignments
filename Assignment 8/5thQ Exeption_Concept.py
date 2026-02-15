
# Q5: Write a Python program that asks the user for two numbers, performs division, and uses a try
#block to catch ZeroDivisionError. If no exception occurs, the else block should print the result.
#The finally block should always print "Operation Complete.";

import sys

try : 

    number1 = int(input("Enter the first number :"))

    number2 = int(input("Enter the second number :"))

    result = number1 / number2 

except ZeroDivisionError :

    print("You Cannot divide by zero")


else :

    print("The result is : " , result)


finally :

    print("Operation is completed")


    print("Yes finally done ")


