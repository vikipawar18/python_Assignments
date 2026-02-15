#Q8: Write a Python program to check if the input year is a leap year or not.

year =int(input("Enter the Year" ))

if(( year % 400 == 0) or ( year % 4 == 0) and (year % 100 != 0)):

    printf("Year is leap year")

else:

    print("Not leap year")

    

