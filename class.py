from datetime import datetime

# Colors for console
RED = "\033[91m"
GREEN = "\033[92m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
RESET = "\033[0m"

# Default Items
items = {
    "Soap": 50,
    "Butter": 70,
    "Mouse": 100
}

def save_receipt(data):
    filename = "receipt.txt"
    with open(filename, "w") as file:
        file.write(data)
    print(GREEN + f"\nReceipt Saved Successfully as {filename}" + RESET)


# ======== SETTINGS MENU LOOP =========
while True:
    print(CYAN + "\n====== Super Shop Billing System ======" + RESET)

    print(YELLOW + "\nCurrent Items:" + RESET)
    for item, price in items.items():
        print(f"{item} - {price}")

    print("\n1. Add New Item")
    print("2. Remove Item")
    print("3. Continue to Billing")

    choice = input("\nEnter your choice: ")

    # ---- ADD ITEM ----
    if choice == "1":
        new_item = input("Enter new item name: ")
        new_price = int(input("Enter price: "))
        items[new_item] = new_price
        print(GREEN + f"Item '{new_item}' Added Successfully!" + RESET)
        continue

    # ---- REMOVE ITEM ----
    elif choice == "2":
        remove_item = input("Enter item name to remove: ")
        if remove_item in items:
            del items[remove_item]
            print(RED + f"Item '{remove_item}' Removed!" + RESET)
        else:
            print(RED + "Item Not Found!" + RESET)
        continue

    # ---- CONTINUE TO BILLING ----
    elif choice == "3":
        break

    else:
        print(RED + "Invalid Option!" + RESET)


# ======== BILLING SECTION =========

print("\nNow enter quantity of each item:\n")
quantities = {}
for item, price in items.items():
    quantities[item] = int(input(f"Enter quantity of {item}: "))


# ---- Billing calculations ----
Total_bill = sum(items[item] * qty for item, qty in quantities.items())

# Discount
if Total_bill >= 10000:
    discount = Total_bill * 0.10
    discount_percent = 10
elif Total_bill >= 1000:
    discount = Total_bill * 0.05
    discount_percent = 5
else:
    discount = 0
    discount_percent = 0

After_Discount = Total_bill - discount

# GST
GST = After_Discount * 0.18
Final = After_Discount + GST

# Date & Time
timestamp = datetime.now().strftime("%d-%m-%Y | %H:%M:%S")

# ---- RECEIPT ----

receipt = "\n=========== SUPER SHOP RECEIPT ===========\n"
receipt += f"Date & Time: {timestamp}\n"
receipt += "------------------------------------------\n"

for item, qty in quantities.items():
    subtotal = items[item] * qty
    receipt += f"{item:10} x {qty:<3} = {subtotal}\n"

receipt += "------------------------------------------\n"
receipt += f"Subtotal           : {Total_bill}\n"
receipt += f"Discount ({discount_percent}%) : {discount}\n"
receipt += f"After Discount     : {After_Discount}\n"
receipt += f"GST (18%)          : {GST}\n"
receipt += "------------------------------------------\n"
receipt += f"FINAL BILL         : {Final}\n"
receipt += "==========================================\n"

# Print receipt to console
print(GREEN + receipt + RESET)

# Save receipt
save = input("Do you want to save the receipt? (yes/no): ")
if save.lower() == "yes":
    save_receipt(receipt)

print(GREEN + "\nThank you! Visit Again!" + RESET)