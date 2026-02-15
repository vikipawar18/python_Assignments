#2. Write program to create a base class staff with code and name. Derive classes
#teacher(subject , publication) , typist (speed) , officer (grade) . Using the typist class as
#base class,create two classes regular(salary) and casual(daily wages).Implement a
#menu driven program for the same.

#1. Teacher
#2. Officer,
#3. Regular Typist
#4. Casaul typist
#5. Exit

class Staff :

    def __init__( self , code , name ):

        self.code = code 

        self.name = name 


class Teacher(Staff) :

    def __init__(self , code , name , subject , publication) :

        super().__init__(code , name )

        self.subject = subject

        self.publication = publication

    def display(self):

        print(" your code is : " , self.code)
        print("your name is : " , self.name)
        print("Your subject is :" , self.subject)
        print("Your publication :" , self.publication)


class Typist(Staff) :

    def __init__(self , code , name , speed):

        super().__init__(code , name )

        self.speed = speed
    
    def display(self):

        print(" your code is : " , self.code)
        print("your name is : " , self.name)
        print("Your speed is :" , self.speed)
       

class Officer(Staff) :

    def __init__(self , code , name , grade) :

        super().__init__(code , name)

        self.grade = grade

    def display(self):

        print(" your code is : " , self.code)
        print("your name is : " , self.name)
        print("Your grade is  is :" , self.grade)
        

class Regular_Typist(Typist) :

    def __init__(self , code , name ,speed ,  salary ) :

        super().__init__(code , name , speed)

        self.salary = salary

    def display(self):

        print(" your code is : " , self.code)
        print("your name is : " , self.name)
        print("Your salary is :" , self.salary)
        print("Your  speed is : " , self.speed)
        


class Casual_Typist(Typist) :

    def __init__(self , code , name , speed , daily_wages) :
        
        super().__init__(code , name , speed )

        self.daily_wages = daily_wages

    def display(self):

        print(" your code is : " , self.code)
        print("your name is : " , self.name)
        print("Your speed is :" , self.speed)
        print("Your daily_weges :" , self.daily_wages)


while True :

    print("1 . Teacher ")

    print("2 . Officer ")

    print("3 . Regular_Typist ")

    print("4 . Casual_Typist ")


    choice = int(input("Enter the choice you want :"))

    if( choice == 1):

        code = int(input(" ENTER YOUR TEACHER CODE :"))

        name = input("ENTER YOUR NAME :")

        subject = input("ENTER THE SUBJECT FOR TEACHING :")

        publication = input("ENTER THE PUBLICATION NAME : ")

        obj1 = Teacher(code , name , subject , publication)

        obj1.display()

    elif( choice == 2 ):

        code = int(input(" ENTER YOUR TEACHER CODE :"))

        name = input("ENTER YOUR NAME :")

        grade = input("ENTER YOUR GRADE :")

        obj2 = Officer(code , name , grade)

        obj2.display()

    elif( choice == 3 ):

        code = int(input(" ENTER YOUR TEACHER CODE :"))

        name = input("ENTER YOUR NAME :")

        speed = int(input("ENTER THE SPEED :"))

        salary = float(input("ENTER YOUR SALARY "))

        obj3 = Regular_Typist(code , name , speed , salary )

        obj3.display()

    elif( choice == 4 ):

        code = int(input(" ENTER YOUR TEACHER CODE :"))

        name = input("ENTER YOUR NAME :")

        speed = int(input("ENTER YOUR SPEED OF WRITING :"))

        daily_wages = input("ENTER THE DAILY WEGES : ")

        obj4 = Casual_Typist(code , name , speed , daily_wages)

        obj4.display()

    else :

        print("THANK YOU ")

        break



