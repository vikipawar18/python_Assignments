
#Q7 Write a program to arrange the following list in to following order

# list1 = [100,200,300,400,500]
# list2 = [500,400,300,200,100]

l1=input("Enter the value you want to store into list :").split(",")

l2 =[]

for i in l1:

    l2.append(int(i))
    
print(l2)

l2.reverse()

print(l2)



