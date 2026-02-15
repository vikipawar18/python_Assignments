
# 9. Write a Python program to read a file line by line 
# and store it into a list.

with open ("count_Line.txt","r") as f:

    lines = f.readlines()

    print(lines)

f.close()