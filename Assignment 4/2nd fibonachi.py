
#Q2 Write a program to display the fibonachi sequence 

def fibonachi(n):

    ''' for fibonachi sequence '''

    a = 0 
    b = 1

    if n <= 0:
        print("need greater number")

    elif n == 1 :
        print(a)

    elif n == 2 :
        print(a)
        print(b)

    else:

        print(a , end = " ")
        print(b , end = " ")

        for i in range(2 , n):

            c = a + b
            print(c , end=" ")
            a = b
            b = c

n = int(input("Enter the number of terms you want  to print :"))

fibonachi(n)
            


