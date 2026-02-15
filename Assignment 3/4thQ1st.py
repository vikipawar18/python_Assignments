#Q4|: Write a menu driven program to perform various list operations, such as:
#1. Append an element
#2. Insert an element at the desired position
#3. Append a list to the given list
#4. Modify an existing element
#5. Delete an existing element by its position
#6. Delete an existing element by its value
#7. Sort the list in ascending order
#. Sort the list in descending order
#9. Display the list
#10.Exit

l1 = []

while True :

    print("1. Append an element")
    print("2. Insert an element at the desired position")
    print("3. Append a list to the given list")
    print("4. Modify an existing element")
    print("5. Delete an existing element by its position")
    print("6. Delete an existing element by its value")
    print("7. Sort the list in ascending order")
    print("8. Sort the list in descending order")
    print("9. Display the list")
    print("10.Exit")

    choice = int(input("Enter your choice: "))

    if ( choice == 1 ) :

        ele = int(input("Enter the Element to append "))

        l1.append(ele)

    elif ( choice == 2 ) :

        position = int(input("Enter the position to insert the element "))

        ele = int(input("enter the element want to insert"))

        l1.insert(position , ele)

    elif( choice == 3 ) :

        n = int(input("Enter the number of element you want to append"))

        l2 = []

        for i in range(n) :

            ele = int(input("enter the element want to eppend"))

            l2.append(ele)

            l1.extend(l2)

    elif ( choice == 4 ) :

        position = int(input("Enter the position to modify the element "))

        ele = int(input("Enter the new element "))

        l1[position] = ele

    elif ( choice == 5 ) :

        position = int(input("Enter the position to delete the element "))

        l1.pop(position)

    elif ( choice == 6 ):

        ele = input("Enter the element to delete")

        l1.remove(ele)

    elif ( choice == 7 ) :

        l1.sort()

    elif ( choice == 8 ) :

        l1.sort(reverse= True)

    elif ( choice == 9 ) :

        print(l1)

    else:

        break


