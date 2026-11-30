cart = []
while True:
    price = input("Enter product price or q to quit: ")
    if price == 'q':
        break
    try:
        price = float(price)
        if price < 0:
            raise ValueError("Negative price not allowed")
        cart.append(price)
        print("Price added successfully")
    except ValueError as e:
        print("Invalid input:", e)
total = 0
for price in cart:
    total = total + price
print("Total Items:", len(cart))
print("Total Bill:", total)