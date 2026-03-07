from inventory import inventory, add_product, record_sale

def show_inventory_report():
    print("\n------ INVENTORY REPORT ------")
    
    for product, quantity in inventory.items():
        print(f"{product} : {quantity} units")
    
    print("-------------------------------")


def menu():
    while True:
        print("\nInventory Menu")
        print("1. Add Product")
        print("2. Record Sale")
        print("3. View Inventory Report")
        print("4. Exit")
        
        choice = input("Enter your choice: ")

        if choice == "1":
            add_product()
        elif choice == "2":
            record_sale()
        elif choice == "3":
            show_inventory_report()
        elif choice == "4":
            print("Exiting program.")
            break
        else:
            print("Invalid choice")


menu()