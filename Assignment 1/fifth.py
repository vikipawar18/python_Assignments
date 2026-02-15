
import cmath
#Q5)Write a Python Program to Solve the quadratic equation ax**2 + bx + c = 0
# Coeffients a, b and c are provided by the user

a =float(input("Enter the first coeffient : " ))
b=float(input("Enter the second coeffient: "))
c=float(input("Enter the  third coeffient: "))

# formula no 1 (Discreminent) 10th std
d = (b**2) - (4*a*c)

# formula no 2   Quadratic equation

x1 =(-b + cmath.sqrt(d))/(2*a)

x2 = (-b - cmath.sqrt(d))/(2*a)


print("The first root is  : " , x1)

print("The second root is : " , x2)





