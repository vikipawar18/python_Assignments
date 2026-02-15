#Q7: write a Python program to find the largest number among the three input numbers

num1 = int(input("Enter the first value : "))

num2 = int(input("Enter the second value : "))

num3 = int(input("Enter the third value"))

if(num1 > num2):

    if(num1>num3):

        print("The first number is greater number  having value  :" , num1)

    else:

        print("The third number is greater bumber having value : " , num3)

else:

    if(num2>num1):

        if(num2>num3):

            print("The Second number is greater bumber having value : " , num2)

        else:

            print("The third number is greater bumber having value : " , num3)

            
