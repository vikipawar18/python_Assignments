#14. Write a program to enter the following records in a binary file:
#Item No integer
#Item_Name string
#Qty integer
#Price float
#Number of records to be entered should be accepted from the user. Read the file to display the
#records in the following format:
#Item No:
#Item Name :
#Quantity:
#Price per item:
#Amount: ( to be calculated as Price * Qty)

import pickle

class Item:
    def __init__(self, item_no, item_name, qty, price):
        self.item_no = item_no
        self.item_name = item_name
        self.qty = qty
        self.price = price

    def display(self):
        print(f"\nItem No : {self.item_no}")
        print(f"Item Name : {self.item_name}")
        print(f"Quantity : {self.qty}")
        print(f"Price per item : {self.price}")
        print(f"Amount : {self.price * self.qty}")


n = int(input("Enter the number of records to be entered : "))

with open("item_records.dat", "wb") as f:
    for i in range(n):
        item_no = int(input("\nEnter the item no: "))
        item_name = input("Enter the item name: ")
        qty = int(input("Enter the quantity: "))
        price = float(input("Enter the price per item: "))

        tem = Item(item_no, item_name, qty, price)
        pickle.dump(tem, f)

print("\n--- Records in File ---")
with open("item_records.dat", "rb") as f:
    try:
        while True:
            obj = pickle.load(f)
            obj.display()
    except EOFError:
        pass
