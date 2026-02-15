

# Write a Python program to read first n lines of a file.

n = int(input("Enter number of lines to read :"))

with open("count_Line.txt", "r") as f:

    for i in range(n):

        line = f.readline()

        print(line)

f.close()

