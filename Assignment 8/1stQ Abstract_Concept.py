# Q1 Create an abstract  class
from abc import ABC , abstractmethod 

class Appliance(ABC):

    @abstractmethod

    def turn_On(self ):

        print("Turn on Appliance  in Abstract method of Abstract class :")

    @abstractmethod

    def turn_Off(self):

        print("Turn off Appliance in Abstact method of Abstract class : ")


class Fan(Appliance):

    def __init__(self):

        pass

    def turn_On(self):


        super().turn_On()

        print("Turn on fan :")


    def turn_Off(self):

        super().turn_Off()

        print("Turn off fan")


class Light(Appliance):

    def __init__(self):

        pass

    def turn_On(self):

        super().turn_On()

        print("Turn on the light :")


    def turn_Off(self):

        super().turn_Off()

        print("turn off the light ")


light = Light()


light.turn_On()


light.turn_Off()









