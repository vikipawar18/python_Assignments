
 # Q6 ) write a python program to find the  sum of natural number using recursion function

def sum( num ) :

    if num <= 1 :

        return  num
    
    else:

        return num + sum( num -1 )
    
num1 = int(input("Enter the nth term : "))

result = sum( num1)

print( result)

