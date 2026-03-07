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



#Add a feature to deduct sold stocks from inventories
product = input("Enter product sold: ")
sold = int(input("Quantity sold: "))

inventory[product] -= sold
