from tkinter import *
from tkinter import messagebox
from datetime import datetime

# Items dictionary
items = {
    "Soap": 50,
    "Butter": 70,
    "Mouse": 100
}

def generate_bill():
    try:
        bill_items = []
        total = 0
        
        for item, qty_var in quantities.items():
            qty = qty_var.get()
            if qty > 0:
                subtotal = items[item] * qty
                bill_items.append((item, qty, subtotal))
                total += subtotal
        
        if total == 0:
            messagebox.showwarning("Empty Cart", "Please add items to cart!")
            return
        
        # Calculate discount
        if total >= 10000:
            discount = total * 0.10
            discount_percent = 10
        elif total >= 1000:
            discount = total * 0.05
            discount_percent = 5
        else:
            discount = 0
            discount_percent = 0
        
        after_discount = total - discount
        gst = after_discount * 0.18
        final = after_discount + gst
        
        # Display receipt
        receipt_text.config(state=NORMAL)
        receipt_text.delete(1.0, END)
        receipt_text.insert(END, "      SUPER SHOP RECEIPT\n")
        receipt_text.insert(END, f"  {datetime.now().strftime('%d-%m-%Y | %I:%M %p')}\n")
        receipt_text.insert(END, "━" * 35 + "\n\n")
        
        for item, qty, subtotal in bill_items:
            receipt_text.insert(END, f"  {item:12} x {qty:<2}  Rs {subtotal}\n")
        
        receipt_text.insert(END, "\n" + "━" * 35 + "\n")
        receipt_text.insert(END, f"  Subtotal:          Rs {total}\n")
        if discount > 0:
            receipt_text.insert(END, f"  Discount ({discount_percent}%):      Rs {discount}\n")
            receipt_text.insert(END, f"  After Discount:    Rs {after_discount}\n")
        receipt_text.insert(END, f"  GST (18%):         Rs {gst:.2f}\n")
        receipt_text.insert(END, "━" * 35 + "\n")
        receipt_text.insert(END, f"\n  TOTAL:          Rs {final:.2f}\n")
        receipt_text.config(state=DISABLED)
        
    except Exception as e:
        messagebox.showerror("Error", "Invalid input!")

def save_receipt():
    content = receipt_text.get(1.0, END).strip()
    if not content:
        messagebox.showwarning("Empty", "Generate a bill first!")
        return
    
    with open("receipt.txt", "w", encoding="utf-8") as file:  # Add encoding='utf-8'
        file.write(content)
    messagebox.showinfo("Saved", "Receipt saved successfully!")


def clear_all():
    for qty_var in quantities.values():
        qty_var.set(0)
    receipt_text.config(state=NORMAL)
    receipt_text.delete(1.0, END)
    receipt_text.config(state=DISABLED)

def add_item():
    name = item_name_entry.get().strip()
    price = item_price_entry.get().strip()
    
    if not name or not price:
        messagebox.showwarning("Input Error", "Please enter both name and price!")
        return
    
    try:
        items[name] = int(price)
        quantities[name] = IntVar(value=0)
        refresh_items()
        item_name_entry.delete(0, END)
        item_price_entry.delete(0, END)
        messagebox.showinfo("Success", f"'{name}' added!")
    except:
        messagebox.showerror("Error", "Price must be a number!")

def remove_item():
    name = remove_item_entry.get().strip()
    if name in items:
        del items[name]
        del quantities[name]
        refresh_items()
        remove_item_entry.delete(0, END)
        messagebox.showinfo("Success", f"'{name}' removed!")
    else:
        messagebox.showerror("Error", "Item not found!")

def update_price():
    """Update the price of an existing product"""
    name = update_item_entry.get().strip()
    new_price = update_price_entry.get().strip()
    
    if not name or not new_price:
        messagebox.showwarning("Input Error", "Please enter both item name and new price!")
        return
    
    if name in items:
        try:
            old_price = items[name]
            items[name] = int(new_price)  # Update dictionary value
            refresh_items()
            update_item_entry.delete(0, END)
            update_price_entry.delete(0, END)
            messagebox.showinfo("Success", f"'{name}' price updated!\nOld: Rs {old_price} → New: Rs {new_price}")
        except:
            messagebox.showerror("Error", "Price must be a number!")
    else:
        messagebox.showerror("Error", f"Item '{name}' not found!")

def refresh_items():
    for widget in items_container.winfo_children():
        widget.destroy()
    
    for item, price in items.items():
        item_frame = Frame(items_container, bg="white", pady=5)
        item_frame.pack(fill=X, padx=10)
        
        Label(item_frame, text=item, font=("Arial", 11), bg="white", width=12, anchor=W).pack(side=LEFT, padx=5)
        Label(item_frame, text=f"Rs {price}", font=("Arial", 11), bg="white", fg="#666", width=8).pack(side=LEFT)
        
        qty_entry = Entry(item_frame, textvariable=quantities[item], font=("Arial", 11), width=8, justify=CENTER, relief=FLAT, bd=1, highlightthickness=1, highlightbackground="#ddd")
        qty_entry.pack(side=RIGHT, padx=5)

# Main window
root = Tk()
root.title("Super Shop Billing System")
root.geometry("1000x700")
root.config(bg="#f5f5f5")

# Header
header = Frame(root, bg="#2c3e50", height=70)
header.pack(fill=X)
header.pack_propagate(False)
Label(header, text="🛒 SUPER SHOP", font=("Arial", 24, "bold"), bg="#2c3e50", fg="white").pack(pady=15)

# Main container
main = Frame(root, bg="#f5f5f5")
main.pack(fill=BOTH, expand=True, padx=20, pady=20)

# LEFT SIDE - Items List
left = Frame(main, bg="white", relief=FLAT, bd=0)
left.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

Label(left, text="Available Products", font=("Arial", 14, "bold"), bg="white", fg="#2c3e50").pack(pady=15)

# Items container with scrollbar
items_canvas = Canvas(left, bg="white", height=250, highlightthickness=0)
items_canvas.pack(fill=BOTH, expand=True)

items_container = Frame(items_canvas, bg="white")
items_canvas.create_window((0, 0), window=items_container, anchor="nw")

quantities = {}
for item in items.keys():
    quantities[item] = IntVar(value=0)
refresh_items()

# Manage Items Section
manage_frame = LabelFrame(left, text=" Manage Items ", font=("Arial", 10, "bold"), bg="white", fg="#2c3e50", padx=15, pady=10)
manage_frame.pack(fill=X, padx=10, pady=10)

# Add Item
Label(manage_frame, text="Add Item:", font=("Arial", 9, "bold"), bg="white").grid(row=0, column=0, sticky=W, pady=5)
item_name_entry = Entry(manage_frame, font=("Arial", 10), width=12, relief=FLAT, bd=1, highlightthickness=1, highlightbackground="#ddd")
item_name_entry.grid(row=0, column=1, padx=5, pady=5)
item_price_entry = Entry(manage_frame, font=("Arial", 10), width=8, relief=FLAT, bd=1, highlightthickness=1, highlightbackground="#ddd")
item_price_entry.grid(row=0, column=2, padx=5, pady=5)
Button(manage_frame, text="+ Add", command=add_item, bg="#27ae60", fg="white", font=("Arial", 9, "bold"), relief=FLAT, cursor="hand2", padx=10).grid(row=0, column=3, padx=5)

# Update Price - NEW FEATURE
Label(manage_frame, text="Update Price:", font=("Arial", 9, "bold"), bg="white", fg="#e67e22").grid(row=1, column=0, sticky=W, pady=5)
update_item_entry = Entry(manage_frame, font=("Arial", 10), width=12, relief=FLAT, bd=1, highlightthickness=1, highlightbackground="#ddd")
update_item_entry.grid(row=1, column=1, padx=5, pady=5)
update_price_entry = Entry(manage_frame, font=("Arial", 10), width=8, relief=FLAT, bd=1, highlightthickness=1, highlightbackground="#ddd")
update_price_entry.grid(row=1, column=2, padx=5, pady=5)
Button(manage_frame, text="↻ Update", command=update_price, bg="#e67e22", fg="white", font=("Arial", 9, "bold"), relief=FLAT, cursor="hand2", padx=10).grid(row=1, column=3, padx=5)

# Remove Item
Label(manage_frame, text="Remove:", font=("Arial", 9, "bold"), bg="white").grid(row=2, column=0, sticky=W, pady=5)
remove_item_entry = Entry(manage_frame, font=("Arial", 10), width=12, relief=FLAT, bd=1, highlightthickness=1, highlightbackground="#ddd")
remove_item_entry.grid(row=2, column=1, padx=5, pady=5)
Button(manage_frame, text="- Remove", command=remove_item, bg="#e74c3c", fg="white", font=("Arial", 9, "bold"), relief=FLAT, cursor="hand2", padx=10).grid(row=2, column=2, columnspan=2, padx=5)

# RIGHT SIDE - Receipt
right = Frame(main, bg="white", relief=FLAT)
right.grid(row=0, column=1, sticky="nsew")

Label(right, text="Receipt", font=("Arial", 14, "bold"), bg="white", fg="#2c3e50").pack(pady=15)

receipt_text = Text(right, font=("Courier", 11), width=35, height=22, relief=FLAT, bd=0, bg="#fafafa", fg="#333", padx=10, pady=10)
receipt_text.pack(padx=15)
receipt_text.config(state=DISABLED)

# Buttons
button_frame = Frame(right, bg="white")
button_frame.pack(pady=15)

Button(button_frame, text="Generate Bill", command=generate_bill, bg="#3498db", fg="white", font=("Arial", 11, "bold"), relief=FLAT, cursor="hand2", width=14, pady=8).grid(row=0, column=0, padx=5)
Button(button_frame, text="Save Receipt", command=save_receipt, bg="#27ae60", fg="white", font=("Arial", 11, "bold"), relief=FLAT, cursor="hand2", width=14, pady=8).grid(row=0, column=1, padx=5)
Button(button_frame, text="Clear", command=clear_all, bg="#95a5a6", fg="white", font=("Arial", 11, "bold"), relief=FLAT, cursor="hand2", width=14, pady=8).grid(row=1, column=0, columnspan=2, pady=5)

# Configure grid weights
main.columnconfigure(0, weight=1)
main.columnconfigure(1, weight=1)
main.rowconfigure(0, weight=1)

root.mainloop()
