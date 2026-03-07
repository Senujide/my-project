inventory = {
    "Rice 5kg Pack": 50,
    "Sugar 1kg Pack": 60,
    "Milk Powder Pack": 30,
    "Biscuits Pack": 45
}

print("Current Inventory")

for product, quantity in inventory.items():
    print(product, quantity)