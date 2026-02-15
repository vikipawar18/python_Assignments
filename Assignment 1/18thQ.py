
# Q18: Write a Python program to get a single string from two given strings, 
#separated by a space and swap the first two characters of each string.
#Sample String : " abc " "xyz"; 
#Expected Result " xyc " "abz";

string1 = "abc"

string2 ="xyz"

print(f"original strings are : {string1} and {string2}")

newString1 = string2[0 : 2] + string1[2 : ]

newString2 = string1[ 0 : 2 ] + string2[ 2 : ]

print(f"new string is : {newString1} and {newString2}")