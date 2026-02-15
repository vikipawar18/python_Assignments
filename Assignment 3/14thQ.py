
#WAP to create a function traiangle to print the following asterisk 
# triangle pattern:

for i in range(1 , 5) : # for row

    for j in range(1 , i +1) : # for column

        print("*" , end=" ")

    print()

for i in range (1 , 4) :  # for row 

    for j in range(1 , 5-i) :  #  for column

        print("*", end=" ")

    print()