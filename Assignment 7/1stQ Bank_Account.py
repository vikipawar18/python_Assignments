
#  Define a class to represent a bank account  includeing the following memebers 

# data memebers
# a ) name of the depositior 
# b ) account number 
# c ) Type of account 
# d ) balance amount in the account 

# Data methods 

# to assign initial values
# to deposite it ammount 
# to withdraw an ammount 
# to display name and balance 

class Bank_Account :


    def __init__(self , ac_Name , ac_Number , ac_Type , ac_Balance ):

        self.ac_Name = ac_Name

        self.ac_Numeber = ac_Number

        self.ac_Type = ac_Type

        self.ac_Balance = ac_Balance


    # def set_ac_Name(self , name):

    #     self.ac_Name = name 

    # def set_ac_Number(self , number ) :

    #     self.ac_Numeber = number

    # def set_ac_Type(self , type) :

    #     self.ac_Type = type

    # def set_ac_Balance(self , balance ) :

    #     self.ac_Balance = balance

    def deposite_Ammount(self , ammount):

        self.ac_Balance += ammount

        return self.ac_Balance

    def withdraw_Ammount(self , ammount) :

        self.ac_Balance -= ammount

        return self.ac_Balance
    
    def display(self):

        print("The Account Holder name is :", self.ac_Name)

        print("the balance is in account is : " , self.ac_Balance)


while True :

    print("1 . new Customer ")

    print("2 . Deposite ")

    print("3 . withdrawal ")

    print("4 . Display ")

    print("5 . Exit ")


    choice = int(input("Enter the your choice : "))

    if(choice == 1 ):

        name = input("Enter your name : ")


        number = int(input("Enter the account number :"))
    

        actype = input("Enter the account type :")


        balance = float(input("Enter the ammount :"))

        obj1 = Bank_Account(name , number , actype , balance )


    elif(choice == 2 ):

        ammount = float(input("Enter the Ammount :"))

        x = obj1.deposite_Ammount(ammount)

        print("The mmount in your account is :"  , x)

    elif( choice == 3) :

        ammount = float(input("Enter the ammount you want to withdraw : "))

        y = obj1.withdraw_Ammount(ammount)

        print("the ammount in you account after withdrawing is : " , y)

    elif( choice == 4) :

        obj1.display()

    else :

        print("Thank you Bc Log0 ")

        break










    


    

    

