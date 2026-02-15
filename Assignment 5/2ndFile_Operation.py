
#2.   Write a program that counts lines and characters in a file. With your favorite text editor, code
#a Python module called mymod.py, which exports three top-level names:
#a) A countLines(name) function that reads an input file and counts the number of lines
#in it
#b) A countChars(name) function that reads an input file and counts the number of
#characters in it
#c) A test(name) function that calls both counting functions with a given input filename.
#All three mymod functions should expect a filename string to be passed in.
#Now, test your module interactively, using import and name qualification to fetch your
#exports.

import os 

os.chdir("C:\Users\vicky\OneDrive\Desktop\CDAC_PG_DAI (Noida)\Assignment 5\count_Lines_And_Character.txt")

def countLines(name):

    with open(name, "r") as f:

        lines = f.readlines()

        return len(lines)
    
def countChars(name):

    with open (name, "r") as f:

        con  = f.read()

        return len(con)

def test(name):

    lines =  countLines(name)

    print("number of lines in file :",lines)

    characters = countChars(name)

    print("number of character in file is : ", characters)

test("count_Lines_And_Character.txt") 