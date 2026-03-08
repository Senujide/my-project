inventory = {
    "Rice 5kg Pack": 50,
    "Sugar 1kg Pack": 60,
    "Milk Powder Pack": 30,
    "Biscuits Pack": 45
}


def add_product():
    product = input("Enter product name: ")
    quantity = int(input("Enter quantity: "))
    
    if product in inventory:
        inventory[product] += quantity # Adds to current stock
        print(f"Updated {product}. New total: {inventory[product]}")
    else:
        inventory[product] = quantity
        print(f"Added new product: {product}")



#Add a function to deduct sold stocks from inventories
def record_sale():
    product = input("Enter product sold: ")
    if product in inventory:
        sold = int(input("Enter quantity sold: "))
        if sold <= inventory[product]:
            inventory[product] -= sold
            print("Sale recorded.")
        else:
            print("Not enough stock.")
    else:
        print("Product not found.")

#remove product from inventory

def delete_product():
    product = input("Enter product name to remove: ")
    if product in inventory:
        del inventory[product]
        print(f"Successfully removed {product} from the system.")
    else:
        print("Product not found.")
