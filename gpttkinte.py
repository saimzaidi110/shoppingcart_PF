from tkinter import *
from tkinter import messagebox
from datetime import datetime

root = Tk()
root.title("Card Style Shopping Cart")
root.geometry("1200x750")
root.config(bg="#f5f5f5")

# -----------------------------
# DEFAULT ITEMS & ICONS
# -----------------------------
items = {
    "Soap": 50,
    "Butter": 70,
    "Mouse": 100
}

icons = {
    "Soap": "🧼",
    "Butter": "🧈",
    "Mouse": "🖱️"
}

quantities = {item: IntVar(value=0) for item in items}

# -----------------------------
# REFRESH PRODUCT GRID
# -----------------------------
def refresh_grid():
    for widget in grid_frame.winfo_children():
        widget.destroy()
    
    quantities.clear()
    for item in items:
        quantities[item] = IntVar(value=0)

    row = 0
    col = 0

    for item, price in items.items():
        card = Frame(grid_frame, bg="white", bd=1, relief=SOLID)
        card.grid(row=row, column=col, padx=15, pady=15)

        Label(card, text=icons.get(item, "📦"), font=("Arial", 30), bg="white").pack(pady=10)
        Label(card, text=item, font=("Arial", 12, "bold"), bg="white").pack()
        Label(card, text=f"Rs {price}", font=("Arial", 11), bg="white", fg="#555").pack()

        qty_frame = Frame(card, bg="white")
        qty_frame.pack(pady=10)

        def dec(name=item):
            if quantities[name].get() > 0:
                quantities[name].set(quantities[name].get() - 1)

        def inc(name=item):
            quantities[name].set(quantities[name].get() + 1)

        Button(qty_frame, text="-", width=3, command=dec, bg="#e74c3c", fg="white").pack(side=LEFT)
        Label(qty_frame, textvariable=quantities[item], width=5, bg="white", font=("Arial", 12)).pack(side=LEFT)
        Button(qty_frame, text="+", width=3, command=inc, bg="#2ecc71", fg="white").pack(side=LEFT)

        col += 1
        if col == 3:
            col = 0
            row += 1

# -----------------------------
# BILL LOGIC
# -----------------------------
def generate_bill():
    receipt_text.config(state=NORMAL)
    receipt_text.delete(1.0, END)

    total = 0
    bill_items = []

    for item, qty_var in quantities.items():
        qty = qty_var.get()
        if qty > 0:
            subtotal = items[item] * qty
            bill_items.append((item, qty, subtotal))
            total += subtotal

    if total == 0:
        messagebox.showwarning("Empty", "Your cart is empty!")
        return

    if total >= 10000:
        discount = total * 0.10
    elif total >= 1000:
        discount = total * 0.05
    else:
        discount = 0

    after_discount = total - discount
    gst = after_discount * 0.18
    final = after_discount + gst

    receipt_text.insert(END, "     SUPER SHOP RECEIPT\n")
    receipt_text.insert(END, f"   {datetime.now().strftime('%d-%m-%Y | %I:%M %p')}\n")
    receipt_text.insert(END, "━" * 40 + "\n\n")

    for item, qty, subtotal in bill_items:
        receipt_text.insert(END, f"{item:12} x {qty:<2} = Rs {subtotal}\n")

    receipt_text.insert(END, "\n" + "━" * 40 + "\n")
    receipt_text.insert(END, f"Subtotal: Rs {total}\n")
    receipt_text.insert(END, f"Discount: Rs {discount}\n")
    receipt_text.insert(END, f"GST (18%): Rs {gst:.2f}\n")
    receipt_text.insert(END, "━" * 40 + "\n")
    receipt_text.insert(END, f"TOTAL: Rs {final:.2f}\n")

    receipt_text.config(state=DISABLED)

# -----------------------------
# SAVE RECEIPT
# -----------------------------
def save_receipt():
    text = receipt_text.get(1.0, END).strip()
    if not text:
        messagebox.showwarning("Empty", "Generate bill first!")
        return
    with open("receipt.txt", "w", encoding="utf-8") as f:
        f.write(text)
    messagebox.showinfo("Saved", "Receipt saved!")

# -----------------------------
# CLEAR CART
# -----------------------------
def clear_cart():
    for qty in quantities.values():
        qty.set(0)
    receipt_text.config(state=NORMAL)
    receipt_text.delete("1.0", END)
    receipt_text.config(state=DISABLED)

# -----------------------------
# ADMIN — ADD ITEM
# -----------------------------
def add_item():
    name = add_name.get().strip()
    price = add_price.get().strip()

    if not name or not price:
        messagebox.showwarning("Input Error", "Enter name and price")
        return

    if name in items:
        messagebox.showerror("Error", "Item already exists!")
        return

    try:
        price = int(price)
    except:
        messagebox.showerror("Error", "Invalid price!")
        return

    items[name] = price
    icons[name] = "📦"
    refresh_grid()
    update_dropdowns()

    add_name.delete(0, END)
    add_price.delete(0, END)

    messagebox.showinfo("Added", f"'{name}' added successfully!")

# -----------------------------
# ADMIN — UPDATE PRICE
# -----------------------------
def update_price():
    name = update_name_var.get()
    new_price = update_price_entry.get().strip()

    if not new_price:
        messagebox.showwarning("Input Error", "Enter new price")
        return

    try:
        items[name] = int(new_price)
    except:
        messagebox.showerror("Error", "Invalid price!")
        return

    refresh_grid()
    update_price_entry.delete(0, END)
    messagebox.showinfo("Updated", f"Price updated for '{name}'")

# -----------------------------
# ADMIN — REMOVE ITEM
# -----------------------------
def remove_item():
    name = remove_name_var.get()

    if name in items:
        del items[name]
        del icons[name]
        refresh_grid()
        update_dropdowns()
        messagebox.showinfo("Removed", f"'{name}' removed!")
    else:
        messagebox.showerror("Error", "Item not found")

# -----------------------------
# UPDATE ALL DROPDOWNS
# -----------------------------
def update_dropdowns():
    names = list(items.keys())
    update_name_menu["menu"].delete(0, END)
    remove_name_menu["menu"].delete(0, END)

    for n in names:
        update_name_menu["menu"].add_command(label=n, command=lambda v=n: update_name_var.set(v))
        remove_name_menu["menu"].add_command(label=n, command=lambda v=n: remove_name_var.set(v))

    update_name_var.set(names[0])
    remove_name_var.set(names[0])

# -----------------------------
# HEADER
# -----------------------------
header = Frame(root, bg="#2c3e50", height=70)
header.pack(fill=X)
Label(header, text="🛒 SHOPPING CART", fg="white", bg="#2c3e50",
      font=("Arial", 22, "bold")).pack(pady=15)

# -----------------------------
# LAYOUT
# -----------------------------
main = Frame(root, bg="#f5f5f5")
main.pack(fill=BOTH, expand=True)

left_frame = Frame(main, bg="#f5f5f5")
left_frame.pack(side=LEFT, fill=BOTH, expand=True, padx=15)

# Scrollable Product Grid
canvas = Canvas(left_frame, bg="#f5f5f5", highlightthickness=0)
scroll = Scrollbar(left_frame, orient=VERTICAL, command=canvas.yview)
canvas.pack(side=LEFT, fill=BOTH, expand=True)
scroll.pack(side=RIGHT, fill=Y)
canvas.configure(yscrollcommand=scroll.set)

grid_frame = Frame(canvas, bg="#f5f5f5")
canvas.create_window((0, 0), window=grid_frame, anchor="nw")

grid_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

refresh_grid()

# -----------------------------
# RIGHT SIDE — RECEIPT + ADMIN PANEL
# -----------------------------
right = Frame(main, bg="white", width=350, bd=1, relief=SOLID)
right.pack(side=RIGHT, fill=Y, padx=10)

# Receipt
Label(right, text="Receipt", font=("Arial", 15, "bold"), bg="white").pack(pady=10)

receipt_text = Text(right, font=("Courier", 11), width=35, height=18, bg="#fafafa", relief=FLAT)
receipt_text.pack(padx=10)
receipt_text.config(state=DISABLED)

Button(right, text="Generate Bill", bg="#3498db", fg="white", font=("Arial", 12, "bold"),
       relief=FLAT, command=generate_bill).pack(fill=X, padx=20, pady=5)

Button(right, text="Save Receipt", bg="#2ecc71", fg="white", font=("Arial", 12, "bold"),
       relief=FLAT, command=save_receipt).pack(fill=X, padx=20, pady=5)

Button(right, text="Clear Cart", bg="#95a5a6", fg="white", font=("Arial", 12, "bold"),
       relief=FLAT, command=clear_cart).pack(fill=X, padx=20, pady=5)

# -----------------------------
# ADMIN PANEL
# -----------------------------
admin = LabelFrame(right, text="Admin Controls", bg="white", padx=10, pady=10,
                   font=("Arial", 11, "bold"))
admin.pack(fill=X, padx=10, pady=10)

# Add Product
Label(admin, text="Add Product:", bg="white").grid(row=0, column=0, sticky=W)
add_name = Entry(admin, width=12)
add_name.grid(row=0, column=1)

add_price = Entry(admin, width=7)
add_price.grid(row=0, column=2, padx=5)

Button(admin, text="Add", bg="#27ae60", fg="white", command=add_item).grid(row=0, column=3, padx=5)

# Update Price
Label(admin, text="Update Price:", bg="white").grid(row=1, column=0, pady=8, sticky=W)

update_name_var = StringVar()
update_name_var.set(list(items.keys())[0])
update_name_menu = OptionMenu(admin, update_name_var, *items.keys())
update_name_menu.grid(row=1, column=1)

update_price_entry = Entry(admin, width=7)
update_price_entry.grid(row=1, column=2, padx=5)

Button(admin, text="Update", bg="#e67e22", fg="white", command=update_price).grid(row=1, column=3)

# Remove Product
Label(admin, text="Remove:", bg="white").grid(row=2, column=0, pady=8, sticky=W)

remove_name_var = StringVar()
remove_name_var.set(list(items.keys())[0])
remove_name_menu = OptionMenu(admin, remove_name_var, *items.keys())
remove_name_menu.grid(row=2, column=1)

Button(admin, text="Remove", bg="#e74c3c", fg="white", command=remove_item).grid(row=2, column=3, padx=5)

update_dropdowns()

root.mainloop()
