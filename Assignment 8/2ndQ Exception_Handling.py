

try:
    list1 = []

    size = int(input("Enter the size of list you want to store the element in the list: "))

    for i in range(size):
        val = int(input("Enter the value: "))
        list1.append(val)   

    x = int(input("Enter the index you want to access the element: "))

    l1 = list1[x]   
    print("As per your index choice, the element at that index is:", l1)

except IndexError:
    print("You entered a wrong index!")

finally:
    print("Yes, program ran successfully :)")
