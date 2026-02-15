

# Q1 Write a program to  make simple  calculater  that can add , sub , mul , div  
# using fun 

def addition(num1 , num2):

    '''This function add two variables '''

    result = num1 + num2

    return result

def substraction(num1 , num2):

    ''' This function subtract two number '''

    result = num1 - num2

    return result

def multiplication( num1 , num2 ):

    ''' This function  multiply two numbers'''

    result = num1 * num2 

    return result

def division( num1 , num2 ):

    ''' This function divides two numbers '''

    if num2 != 0:
        result = num1 / num2
    else:
        result = " we cannot divide by zero"

    return result


num1 = float(input("Enter the first  numbers : "))

num2 = float(input("Enter the second number : "))


while( True ):

    print(" Enter 1 for Addition ")
    print(" Enter 2 for  substrction")
    print(" Enter 3 for multiplication")
    print(" Enter 4 for division ")
    print("Enter 5 for exit the program")

    choise = int(input("Enter the choise you want to perform :"))


    if(choise == 1):
        
        x=addition(num1 , num2)
        print(x)

    elif(choise ==2 ):

        x = substraction(num1 , num2)
        print(x)

    elif(choise == 3):

         x = multiplication( num1 , num2)
         print(x)

    elif(choise == 4):

        x = division(num1 , num2)
        print(x)

    else:

        print("chala jaa")
        break



    
