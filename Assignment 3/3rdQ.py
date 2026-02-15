
#Q3)  Write a program to find the square of first 10 even  natural numbers
count =0
for i in range(0 ,100):

    if(i %2 ==0):

        x = i*i

        print(f"The Square of :{i} is :{x}")

        count +1

    if( count == 10):
        break


        
