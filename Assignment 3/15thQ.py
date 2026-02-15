
# Q15: Write a python program to print following multiplication 
# table on the baics if user input

for i in range(1,11) : 

    if(i == 10) :

        print(i , "|", end=" ")

    else :

     print( i , " | " , end=" ")


    for j in range(1,11) :

        print(i*j , end="\t")

    print()



    
