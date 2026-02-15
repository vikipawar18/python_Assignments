
# Q4: Write a custom exception InvalidAgeError that will be raised if a user inputs an age less than
#0 or greater than 150. Implement exception handling to handle this custom exception.

class InvalidAgeError(Exception):

    def __init__(self , age , msg):

        self.age = age 

        self.age = age

        super().__init__(self , msg )
try :

    age = int(input("Enter the your age :"))

    if( age <= 0 or age >=150):

        raise InvalidAgeError(age,f"Invalid age :{age}.Age must be between 0 and 120")
    
    else :

        print(" Valid Age Thank you :")
    
except InvalidAgeError as inv :

    print(f"Error : {inv} \n(Invalid age is {inv.age})")