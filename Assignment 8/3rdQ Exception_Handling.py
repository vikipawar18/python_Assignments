
# Q3: Write a program that asks the user for a file name and tries to open the file. If the file doesn't
#exist, handle the FileNotFoundError. Also, handle the case where the user enters non-numeric
#data for the file content using a ValueError.

import sys

try :

    file_Name = input("Enter the file name :")

    with open(file_Name , 'r') as f :

        content = f.read()

        number = int(content)

        print("The number in the file is :" , number )

except FileNotFoundError as fn :

    print('Error is :' , fn)


except ValueError as ve :

    print("Error is :" , ve)


finally :

    print("Completed program")