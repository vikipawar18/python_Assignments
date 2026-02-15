
#9: Write a Python class which has two methods get_String and print_String. get_String accept a
#string from the user and print_String print the string in upper case.


class Operation_String :

    def __init__(self): 
        
        self.string = ""

    def get_string(self , string):
        
        self.string = string 
        
    def print_string(self):

        print(self.string.upper())

string1 = input("Enter the string :")


str1 = Operation_String()

str2 = str1.get_string(string1)

str1.print_string()

