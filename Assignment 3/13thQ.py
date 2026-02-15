
# Q13: WAP to print the following asterisk pattern:

#  *
#  * *
#  * * *
#  * * * *
#  * * * * *

for i  in range(1 , 6 ) : # for row

    for j in range( 1 , i + 1 ) :

        print("*" , end =" ")

    print()