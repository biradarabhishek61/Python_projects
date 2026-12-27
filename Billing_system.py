print("================================")
print("     AVALANCHE SUPERMARKET")
print("          BILLING")
print("================================")

# Creating an empty dictionary
products = {}

# Taking number of products
n = int(input("Enter number of products: "))

# Getting product details
for i in range(n):

    print("\nProduct", i + 1)

    name = input("Enter product name: ")
    price = float(input("Enter product price: "))
    quantity = int(input("Enter quantity: "))

    # Storing product details
    products[name] = {
        "price": price,
        "quantity": quantity
    }


# Calculating bill
subtotal = 0

print("\n================================")
print("           FINAL BILL")
print("================================")

print("Product\t\tPrice\t\tQuantity\t\tTotal")

for name, details in products.items():

    price = details["price"]
    quantity = details["quantity"]

    total = price * quantity

    subtotal = subtotal + total

    print(name,"\t\t", price,"\t\t", quantity,"\t\t", total)


# Applying discount
if subtotal >= 5000:
    discount = subtotal * 10 / 100

elif subtotal >= 2000:
    discount = subtotal * 5 / 100

else:
    discount = 0


# Calculating tax
amount_after_discount = subtotal - discount

tax = amount_after_discount * 5 / 100

# Final bill
final_amount = amount_after_discount + tax


# Printing bill summary
print("\n================================")
print("Subtotal:          Rs.", subtotal)
print("Discount:          Rs.", discount)
print("Tax (5%):          Rs.", tax)
print("--------------------------------")
print("Final Amount:      Rs.", final_amount)
print("================================")
print("       THANK YOU! VISIT AGAIN")
print("================================")