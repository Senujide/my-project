inventory = {
    "Rice 5kg Pack": 50,
    "Sugar 1kg Pack": 60,
    "Milk Powder Pack": 30,
    "Biscuits Pack": 45
}


#add product and quantity
product = input("Enter new product name: ")
quantity = int(input("Enter quantity: "))

inventory[product] = quantity

print(inventory)