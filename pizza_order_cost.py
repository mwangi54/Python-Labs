# Pizza Order Cost Calculator

# Step 1: Get user input
size = input("Enter pizza size (small or large): ").lower()
toppings = int(input("Enter number of toppings: "))
distance = float(input("Enter delivery distance in miles: "))

# Step 2: Determine size for base price
if size == "small":
    base_price = 8
elif size == "large":
    base_price = 12
else:
    print("Invalid pizza size selected.")
    exit()

# Step 3: Calculate toppings cost
toppings_cost = toppings * 1

# Step 4: Calculate delivery fee
if distance == 0:
    delivery_fee = 0   # pickup
elif distance <= 5:
    delivery_fee = 2
else:
    delivery_fee = 2 + (distance - 5) * 1

# Step 5: Calculate total cost
total_cost = base_price + toppings_cost + delivery_fee

# Step 6: Display result
print(f"\n--- Order Summary ---")
print(f"Pizza size: {size.capitalize()}")
print(f"Toppings: {toppings}")
print(f"Delivery distance: {distance} miles")
print(f"Total cost: ${total_cost:.2f}")