
#Q12: Write a program to rotate a list to the right by k steps.

#Example: [1,2,3,4,5], k=2 → [4,5,1,2,3].

k = int(input("Enter the value you want : "))

list1 = [ 1 , 2 , 3 , 4 , 5 ]

x= list1[ -(k) :  ] + list1[  : -(k)]

print(x)
