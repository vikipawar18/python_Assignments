#Q.9. Define a function overlapping() that takes two lists and returns True if they have at least one
#member in common, False otherwise.

def overlapping(list1, list2):
    
    for item in list1:
        
        if item in list2:
            return True
    
    return False



list1 = input("Enter elements of first list : ").split()
list2 = input("Enter elements of second list: ").split()

if overlapping(list1, list2):
    print("The lists have at least one member in common.")
else:
    print("The lists do not have any member in common.")
