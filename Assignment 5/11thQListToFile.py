
# 11. Write a Python program to write a list content to 
# a file.

l1 = ["Aditya bro sahi kr raha hain apni dad ki suna kr "]

with open("readfileOperation.txt","w") as f:

    #f.write(str(l1)) store all list in file but with square brackets

    f.writelines(l1) 

    # store all list content in the file without square brackets

f.close()
