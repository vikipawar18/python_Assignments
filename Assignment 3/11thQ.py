#Q 11: write a Program to Remove Punctuations from a String provided by the user. [Hint: use
#punctuation attribute of string module to get all punctuations (i.e. !#$%\&#39;()*+,-
#./:=?@[\\]^_`{|}~ ) ]

import string 

punctions = string.punctuation

string = input("Enter the string you want :")

print(string)

for i in string :

    if(i in punctions):

        string = string.replace(i , " ")

print(" new string is :")

print(string)



