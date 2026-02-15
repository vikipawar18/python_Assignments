
#Q9 Write a program to find the count of  vowels in a string

string = input("Enter the string you want : " )

count = 0

vowels = "aeiou"

for i in string :
    
    if(i in vowels) :

         count = count +1


print("Total count of apperence of vowels : ",count)

"""
for i in string :
     
    if(string[i] == 'a' or 'e' or 'i' or 'o' or 'u') :

        count = count + 1 


print("Total count of apperence of vovels : " , count)

"""    

count1 = 0

count2 = 0

count3 = 0

count4 = 0 

count5 = 0

for i in string :

    if( i == 'a') :
          
          count1 = count1 +1 
    elif(i == 'e') :
         
         count2 = count2 +1
    elif(i== 'i') :
         
         count3 = count3 +1

    elif(i == 'o') :
         
         count4 = count4 +1 

    elif(i == 'u') :
         
         count5 = count5 +1


print( " the count if a is :", count1)

print("The count of e is : ", count2)

print("The count is i is : " , count3)

print("The count is o is : ",count4)

print("The count is u is : " , count5)
    
     