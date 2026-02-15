
num1 = int(input("Enter the first value :"))

num2 = int(input("Enter the second value : "))

print("Enter 1 for Addition : ")
print("Enter 2 for Substraction : ")
print("Enter 3 for Multiplication: ")
print("Enter 4 for Division: ")

choise = int(input("Enter your Choise here : "))

if(choise == 1):
    add = num1 + num2

    print("Additon is : %d ", add)

elif( choise == 2):

    sub = num1- num2

    print("Substraction is : %d:" , sub)

elif( choise == 3):

    mul = num1*num2

    print("Multiplication is : %d " , mul);

elif(choise == 4):

    divi = num1/num2

    print("Division is : %d ", divi)

else:

    print("You Entered wrong choise ;")


    
    
