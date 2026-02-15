
# Q5 Write a python program to find fibonachi sequence using  recursion

def fibonachi(num):

    if num <=  1:

        return num

    else:
        
        return (fibonachi(num - 1) + fibonachi( num-2))        

num = int(input("Enter the nith term to find fibonachi : "))

for i  in range( num):

    x = fibonachi(i)

    print(x)

