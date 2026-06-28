print("=" * 40)
print("             Inventory")
print("=" * 40)

# Inventory written out based on already known values
inventory = {
    "Laptop": {"price": 600.99, "quantity":  1000 },
    "Mouse": {"price":  13.15,  "quantity": 1000},
    "Mousepad": {"price":  6.22, "quantity": 1000},
    "Bluetooth Speaker": {"price":  95.34, "quantity": 9}
}
# format for inventory to be displayed
for item, details in inventory.items():    
    print(f"{item:<20} {details['price']:>10.2f} {details['quantity']:>10}")

print() # For spacing

print("-" * 40)

# Total Inventory Value
total_value = sum(item['price'] * item['quantity'] for item in inventory.values())
print("The total value of inventory is ")
print(str(total_value) + " $USD") 

print("-" * 40)

print() # For spacing

# Lookup item
search = input("Look up item: ")
item = inventory.get(search)
if item:
    print(f"Found: {item}")
else:
    print(f"No item found for '{search}'")

print() # For spacing

# low-stack tracking
low_stock = set()
for item, details in inventory.items():
    if details["quantity"] < 10:
        low_stock.add(item)

# Display what needs to be ordered!
if low_stock:                    
    print("Items low in stock! Please order item(s): ")
    for item in low_stock:
        print(f"- {item}: only {inventory[item]['quantity']} are left")

print() # For spacing

# Update item in inventory!

print("Please ALWAYS Update inventory items below if restock or sale: ")

item = input('Item: ')
inventory[item].update({
    'price': float(input('New price: ')),
    'quantity': int(input('New quantity: '))
})

print("=" * 40)
print("             Updated Inventory")
print("=" * 40)

# Displaying updated inventory
for item, details in inventory.items():    
    print(f"{item:<20} {details['price']:>10.2f} {details['quantity']:>10}")

print("-" * 40)

# Updated Total Inventory Value
total_value = sum(item['price'] * item['quantity'] for item in inventory.values())
print("The total value of inventory is now ")
print(str(total_value) + " $USD") 
