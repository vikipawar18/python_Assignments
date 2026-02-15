
# Q6) Write a python program ,

sub1 = int(input("Enter the marks for sub1 : " ))

sub2 = int(input("Enter the marks for sub2 : " ))

sub3 = int(input("Enter the marks for sub3 : " ))

sub4 = int(input("Enter the marks for sub4 : " ))

sub5 = int(input("Enter the marks for sub5 : " ))

total_Marks = sub1 + sub2 + sub3 + sub4 + sub5

percentage  = (total_Marks*100)/500

print(percentage)

if(percentage >=60):
    print("First Division")

elif(50<=percentage <=59):
    print("Second Division")

elif(40<=percentage >=49):
    print("Third Division")

elif(percentage < 40 ):
    print("Student Fail : ")

elif( percentage >100):
    print("Invalid .. Something went wrong")

else:
    print("You Entered wrong number : " )
    

