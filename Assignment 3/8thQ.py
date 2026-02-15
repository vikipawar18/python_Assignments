
#Q8) Write a program to  turn every  item of list into  its square

l1=input("Enter the value you want to store into list :").split(",")

l2 =[]

for i in l1:

    l2.append(int(i))

print(l2)

x= len(l2)

print(x)

i =0

while i<x :

    l2[i] = l2[i]**2

    i= i+1

print(l2)






















    

print(l2)
