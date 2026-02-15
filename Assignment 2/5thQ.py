# Q5: Write a Python program to add &#39;ing&#39; at the end of a given string 
# (length should be at least 3).
#If the given string is already ends with &#39;ing&#39; then add &#39;ly&#39; instead.

string = input("Enter the string : ")

if string[-3 : ] == "ing" :

    string = string + "ly"

elif len(string) >= 3 :

    string = string + "ing"

print(string)



