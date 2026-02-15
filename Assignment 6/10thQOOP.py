#10: Write a program to find the area and perimeter of a rectangle using classes and objects.
#Program output should be like this:

class Rectangle :

    def __init__(self , length , breadth):

        self.length = length

        self.breadth = breadth


    def perimeter(self):

        print("The perimeter of reactangle is : " , 2*(self.length + self.breadth))

    def area(self):

        print("The area of reactangle is : " , self.length * self.breadth)

length = int(input("Enter the length of reactangle is : "))

breadth = int(input("enterr the breadth of reactangle is :"))

while(True) :
  
  print( " 1. Area ")

  print(" 2 . perimeter")

  print(" 3 . Exit")

  choice = int(input("Enter your choice :"))

  if( choice == 1):
      
      rect1 = Rectangle(length , breadth)

      rect1.area()

  elif( choice == 2 ):
      
      rect2 = Rectangle(length , breadth )

      rect2.perimeter()

  else:
      
      break