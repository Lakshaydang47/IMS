import pickle
from re import match

# 3.Inventory Management System:

# Create classes for Item and Inventory.
# Implement methods to add new items, update item quantity, delete items, and view all items.
# Use file handling to save and load inventory data.


class Inventory:
    def __init__(self):
        self.inventory_no = 0
        self.date = ''
        self.location = '' 
        self.category = ''

    def inputInventory(self):
        print(" __________________________________ ")
        print("|  Enter the details of Inventory  |")
        print("|__________________________________|")
        self.inventory_no = int(input("Inventory No: "))
        self.date = input("Date: ")
        self.location = input("Location: ")
        self.category = input("Category: ")
        print(" __________________________________ ")

    def displayInventory(self):
        print(" __________________________________ ")
        print("|         Inventory Details        |")
        print("|__________________________________|")
        print(f"Inventory No: {self.inventory_no}")
        print(f"Date: {self.date}")
        print(f"Location: {self.location}")
        print(f"Category: {self.category}")
        print(" __________________________________ ")

class Item(Inventory):
    def __init__(self):
        super().__init__()
        self.item_id = 0
        self.item_name = ''
        self.quantity = 0
        self.price = 0.0
        self.item_description = ''
        self.rating = 0.0
        self.subCategory = ''
    
    def inputItem(self):
        print(" __________________________________ ")
        print("|         Enter Item Details       |")
        print("|__________________________________|")
        self.item_id = int(input("Item ID: "))
        self.item_name = input("Item Name: ")
        self.quantity = int(input("Quantity: "))
        self.price = float(input("Price: "))
        self.item_description = input("Item Description: ")
        self.rating = float(input("Rating (1-5): "))
        self.subCategory = input("Sub Category: ")
        print(" __________________________________ ")

    def displayItem(self):
        print(" __________________________________ ")
        print("|         Item Details             |")
        print("|__________________________________|")
        print(f"Item ID: {self.item_id}")
        print(f"Item Name: {self.item_name}")
        print(f"Quantity: {self.quantity}")
        print(f"Price: {self.price}")
        print(f"Description: {self.item_description}")
        print(f"Rating: {self.rating}")
        print(f"Sub Category: {self.subCategory}")
        print(" __________________________________ ")

    def searchItem(self, item_id):
        return self.item_id == item_id
    
loop = True

while loop:
    print(" __________________________________ ")
    print("|       Inventory & Items          |")
    print("|__________________________________|")
    print("Enter your choice: ")
    print("1.Add new items: ")
    print("2.Update item quantity: ")
    print("3.Delete items: ")
    print("4.View all items: ")
    print("5.Search item: ")
    print("6.Exit")
    print(" __________________________________ ")


    choice = int(input("Choice: "))

    i = Item()

    match choice:
        case 1:
            with open("inventoryDatabase.dat", "ab") as f:
                n = int(input("How many items? "))
                for _ in range(n):
                    i.inputInventory()
                    i.inputItem()
                    pickle.dump(i, f, pickle.HIGHEST_PROTOCOL)
         
        case 2:
            item_id = int(input("Enter Item ID to update: ")    )
            records = []
            updated = False
            try:
                with open("inventoryDatabase.dat", "rb") as f:
                    while True:
                        try:
                            item = pickle.load(f)
                            if item.searchItem(item_id):
                                print(" __________________________________ ")
                                print("|    Found!! Enter new details     |")
                                print("|__________________________________|")
                                item.inputInventory()
                                item.inputItem()
                                updated = True
                            records.append(item)
                        except EOFError:
                            break
            except FileNotFoundError:
                print("No records found.")
            
            with open("inventoryDatabase.dat", "wb") as f:
                for record in records:
                    pickle.dump(record,f, pickle.HIGHEST_PROTOCOL)

            if updated:
                print(" __________________________________ ")
                print("|         Update Successful        |")
                print("|__________________________________|")
            else:
                print(" __________________________________ ")
                print("| Update Failed (RECORD NOT FOUND) |")
                print("|__________________________________|")
            
          
        case 3:
            item_id = int(input("Enter Item ID to delete: "))
            records = []
            found = False
            try:
                with open("inventoryDatabase.dat","rb") as f:
                    while True:
                        try:
                            i = pickle.load(f)
                            if not i.searchItem(item_id):
                                records.append(i)
                            else:
                                found = True
                        except EOFError:
                            break
            except FileNotFoundError:
                print(" __________________________________ ")
                print("|          No Item Found!!!        |")
                print("|__________________________________|")

            with open("inventoryDatabase.dat", "wb") as f:
                for record in records:
                    pickle.dump(record, f, pickle.HIGHEST_PROTOCOL)

            if found:
                print(" __________________________________ ")
                print("|    Item Deleted Successfully     |")
                print("|__________________________________|")
            else:
                print(" __________________________________ ")
                print("|          Deletion Failed         |")
                print("|__________________________________|")
      

        case 4:
            try:
                with open("inventoryDatabase.dat","rb") as f:
                    while True:
                        try: 
                            i = pickle.load(f)
                            i.displayInventory()
                            i.displayItem()
                        except EOFError:
                            break
            except FileNotFoundError:
                print("No records found.")

        case 5:
            Item_id = int(input("Enter Item ID: "))
            found = False
            try:
                with open("inventoryDatabase.dat", "rb") as f:
                    while True:
                        try:
                            i = pickle.load(f)
                            if i.searchItem(item_id):
                                print("Found")
                                i.displayInventory()
                                i.displayItem()
                                found = True
                                break
                        except EOFError:
                            break
            except FileNotFoundError:
                print("No records found.")
            
            if not found:
                 print("Not Found")
            break
        case 6:
            loop = False
            print(" __________________________________ ")
            print("|         Thank You!               |")   
            print("|__________________________________|")
            print(" __________________________________ ")
            print("|         Exiting...               |")
            print("|__________________________________|")
            print(" __________________________________ ")
            print("|         Goodbye!                 |")
            print("|__________________________________|")
            print(" __________________________________ ")
            print("|         Have a nice day!         |")
            print("|__________________________________|")
            print(" __________________________________ ")
            print("|         See you soon!            |")
            print("|__________________________________|")
            break
    
        case _:
            print(" __________________________________ ")
            print("|         Invalid Choice!!         |")   
            print("|__________________________________|")
            print("Please try again.")
            
            

       