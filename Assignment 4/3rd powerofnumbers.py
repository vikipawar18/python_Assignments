
# Q3 Wite a program to display  the  power of 2  using lambda function
n = int(input("Enter the number you want  to find the  power up to that number : "))

for i in range (1 , n+1):

    a = lambda x : x**2

    print(a(i))