
#Q7: If a five-digit number is input through the keyboard, write a program to calculate the sum
#of its digits without using any loop. (Hint: Use the modulus operator ‘%’)

import math

num = int(input("Enter the five digit number : "))
mod1 = num %10
num = num // 10

mod2 = num % 10
num = num // 10

mod3 = num % 10
num = num // 10

mod4 = num %10
num = num // 10

mod5 = num % 10
num = num // 10

add = mod1 + mod2 + mod3 + mod4 + mod5

print("The Addition  is : " , add)


          
          
          
          
