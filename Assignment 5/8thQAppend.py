
#Write a Python program to append text to a file and 
# display the text.

with open("count_Line.txt","a") as f:

    f.write(" Aditya bro sahi ja raha hain  apni dad ki suna kr ")


with open ("count_Line.txt", "r") as f:

    print(f.read())