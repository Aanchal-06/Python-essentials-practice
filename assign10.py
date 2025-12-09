products = {
    "T-shirt": 499,
    "Jeans": 1299,
    "Shoes": 1999,
    "Watch": 899,
    "Bag": 1599
}

min_price = int(input("Enter minimum price: "))
max_price = int(input("Enter maximum price: "))

print(f"\nProducts between ₹{min_price} and ₹{max_price}:")
for item, price in products.items():
    if min_price <= price <= max_price:
        print(item, "costs ₹", price)
