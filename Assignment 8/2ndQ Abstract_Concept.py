
from abc import ABC , abstractmethod

class Shape(ABC):

    @abstractmethod
    def area(self):

        print("Calculate area of shape :")

    def display_Shape(self):

        print("Disaply things")


class Circle(Shape) :

    def __init__(self , radius):

        self.radius = radius

    def area(self):

        self._area = (3.14)*(radius**2)

        return self._area
    
    def display_Shape(self):

        super().display_Shape()

        print("The Area of circle is : " , self._area)


class Rectangle(Shape):

    def __init__(self , length , breadth ):

        super().__init__()

        self.length = length

        self.breadth = breadth

    def area(self):

       self.result = self.length * self.breadth

       return self.result
    
    def display_Shape(self):

        super().display_Shape()

        print('The area of rectangle is : ', self.result)


radius = int(input("Enter the radius of circle :"))
c1 = Circle(radius)
result1 = c1.area()
c1.display_Shape()
print(result1)


length = float(input("Enter the value for the length of cirlce :"))
breadth = float(input("Enter the value for the breadth of rectangle :"))
r1 = Rectangle(length , breadth)
result2 = r1.area()
r1.display_Shape()
print(result2)



        
    




