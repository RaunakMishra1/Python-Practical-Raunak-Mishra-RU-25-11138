# Name:
# Roll No:
# Unit: 2
# Question: 2.1

import billing_utils
import math
import datetime

# Store inventory
inventory = {
    101: {"name": "Laptop", "price": 40000, "stock": 5, "category": "Electronics"},
    102: {"name": "Mouse", "price": 500, "stock": 10, "category": "Electronics"},
    103: {"name": "Book", "price": 300, "stock": 15, "category": "Education"},
    104: {"name": "Bag", "price": 1000, "stock": 8, "category": "Fashion"}
}

cart = []
categories = set()
promo_items = {"Electronics", "Fashion"}

print("===== RETAIL STORE =====")

while True:
    print("\nAvailable Products:")

    for code, item in inventory.items():
        print(code, item["name"], item["price"], "Stock:", item["stock"])

    code = int(input("\nEnter product code (0 to finish): "))

    if code == 0:
        break

    if code not in inventory:
        print("Invalid Product Code")
        continue

    quantity = int(input("Enter quantity: "))

    if quantity <= 0 or quantity > inventory[code]["stock"]:
        print("Invalid quantity or insufficient stock")
        continue

    product = inventory[code]

    cart.append({
        "name": product["name"],
        "price": product["price"],
        "quantity": quantity
    })

    product["stock"] -= quantity
    categories.add(product["category"])

print("\nUnique Purchased Categories:", categories)

print("Promotional Categories:", promo_items)

print("Common Categories:", categories & promo_items)

print("All Categories:", categories | promo_items)

# Using math module
print("Rounded item count:", math.ceil(len(cart)))

# Invoice
billing_utils.print_invoice(cart)

# Timestamp
now = datetime.datetime.now()

print("\nInvoice Date and Time:", now)
print("Thank You for Shopping!")