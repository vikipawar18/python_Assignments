#Q10: write a Program to sort alphabetically the words form a string provided by the user.
#[You can use split() method to split string into a list of words. ]

string = input("Enter the string you want : ")

print(string)

string1= string.split(" ")

print(string1)

string1.sort()

print("The sorted words are:")

for word in string1:
   
   print(word, end=" ")