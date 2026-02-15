
#Q16 : Write a Python program to get a string made of the first 2 and the last 2 chars from a
#given a string.

string = input("Enter the  String  You want ")

length = len(string)

x = string[0 : 2] + string[ length-2 : length]

print(x)
