menu = {
    "pizza": 200,
    "burger": 150,
    "pasta": 180,
    "coffee": 80,
    "noodles": 120,
    "biryani": 250,
    "fried Rice": 130,
    "shawarma": 160,
    "sandwich": 100,
    "faloda": 90,
    "ice cream": 70,
    "chicken mandhi": 240,
    "porotta": 40,
    "alfam": 60,
    "juice": 50
}

order = {}
gst_percent = 5
service_charge_percent = 10

print("======== Menu ========")
for item, price in menu.items():
    print(f"{item}: ₹{price}")

print("\nPlace your order (type 'done' to finish):")
while True:
    item = input("Enter item: ")
    if item.lower() == "done":
        break
    if item in menu:
        qty = int(input("Enter quantity: "))
        order[item] = order.get(item, 0) + qty
    else:
        print("❌ Item not available")

# Bill calculation
subtotal = 0
print("\n---- Order Summary ----")
for item, qty in order.items():
    cost = menu[item] * qty
    subtotal += cost
    print(f"{item} x {qty} = ₹{cost}")

gst = subtotal * gst_percent / 100
service_charge = subtotal * service_charge_percent / 100
total = subtotal + gst + service_charge

print("----------------------------")
print(f"Subtotal: ₹{subtotal}")
print(f"GST ({gst_percent}%): ₹{gst}")
print(f"Service Charge ({service_charge_percent}%): ₹{service_charge}")
print(f"Final Total: ₹{total}")