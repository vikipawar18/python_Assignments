
import sys

try :

    number1 = int(input("Enter the first number :"))

    number2 = int(input("enter the  second number :"))

    result = number1 / number2

except ZeroDivisionError :

    print(" You cannot divide by zero ")

finally :

    print("completed  ")