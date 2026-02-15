#Q17: a Python program to get a string from a given string where all occurrences of its first
#char have been changed to $ except the first char itself.
#Sample String : "restart"
#Expected Result : "resta$t"

string = input("Enter the String you want : ")

print(string)

x = input("Enter the  alphabate you want to")

index = string.find(x )

new_String = string.replace(x ,"$" , 1)

# we are storing the string into another string because the string is immutable and  if we want tochanges something
# in it  then string will create self copie to do operation whatever the operation on it by the copie

print(new_String) 
