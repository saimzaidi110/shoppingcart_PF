while True:
    print("\n====== Super Shop Billing System ======\n")
    print("Items & Prices:")
    print("1. Soap   - 50")
    print("2. Butter - 70")
    print("3. Mouse  - 100\n")

    Soap = 50
    Butter = 70
    Mouse = 100

    # Quantity Input
    qty1 = int(input("Enter Quantity of Soap: "))
    qty2 = int(input("Enter Quantity of Butter: "))
    qty3 = int(input("Enter Quantity of Mouse: "))

    # Total Calculation
    Total_bill = Soap * qty1 + Butter * qty2 + Mouse * qty3
    print("\nTotal Bill (Without Discount/GST):", Total_bill)

    # Discount Rules
    if Total_bill >= 10000:
        discount = (Total_bill * 10) / 100
        discount_percent = 10
    elif Total_bill >= 1000:
        discount = (Total_bill * 5) / 100
        discount_percent = 5
    else:
        discount = 0
        discount_percent = 0

    # Apply Discount
    bill_after_discount = Total_bill - discount

    # GST Apply (18%)
    GST = bill_after_discount * 0.18
    Final_Bill = bill_after_discount + GST

    # Receipt
    print("\n=========== RECEIPT ===========")
    print(f"Soap   x {qty1} = {Soap * qty1}")
    print(f"Butter x {qty2} = {Butter * qty2}")
    print(f"Mouse  x {qty3} = {Mouse * qty3}")
    print("----------------------------------")
    print(f"Subtotal            : {Total_bill}")
    print(f"Discount ({discount_percent}%) : {discount}")
    print(f"After Discount      : {bill_after_discount}")
    print(f"GST (18%)           : {GST}")
    print("----------------------------------")
    print(f"Final Payable Bill  : {Final_Bill}")
    print("==================================\n")

    # Ask user if want to run again
    again = input("Do you want to calculate another bill? (yes/no): ").lower()
    if again != "yes":
        print("\nThank you! Visit Again!")
        break