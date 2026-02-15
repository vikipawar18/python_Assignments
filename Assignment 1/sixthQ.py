
#Q6)Write a Python Program to find the area of triangle
# Three sides of the triangle a, b and c are provided by the user

a = float(input("Enter the first side : "))
b = float(input("Enter the second side : " ))
c = float(input("Enter the third  side : "))

# s=
s = a+b+c / 2

area = ( s*(s-a)*(s-b)*(s-c))**0.5

print("The Area of triangle is : " , area)
 
