

lis = [int(i) for i in input("Enter values: ").split(",")]

a = lambda x: x % 13 == 0

for i in range(len(lis)):

    if a(lis[i]):
        
        print(lis[i])


   


