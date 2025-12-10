from tkinter import *
from tkinter import ttk, messagebox, filedialog
from datetime import datetime
import random
import os

# ==================== DATA INITIALIZATION ====================
items = {
    "Soap": 50,
    "Butter": 70,
    "Mouse": 100
}

# Cart to track selected items
cart = {}
transaction_history = []

# ==================== UTILITY FUNCTIONS ====================
def generate_bill_number():
    """Generate unique 6-digit bill number"""
    return f"INV-{random.randint(100000, 999999)}"

def format_currency(amount):
    """Format number as currency"""
    return f"Rs {amount:,.2f}"

def calculate_totals():
    """Calculate subtotal, discount, tax, and final amount"""
    subtotal = sum(items[item] * qty for item, qty in cart.items())
    
    # Discount logic
    if subtotal >= 10000:
        discount_percent = 10
    elif subtotal >= 1000:
        discount_percent = 5
    else:
        discount_percent = 0
    
    discount = subtotal * (discount_percent / 100)
    after_discount = subtotal - discount
    gst = after_discount * 0.18
    final_total = after_discount + gst
    
    return {
        'subtotal': subtotal,
        'discount': discount,
        'discount_percent': discount_percent,
        'after_discount': after_discount,
        'gst': gst,
        'final_total': final_total
    }

# ==================== CORE FUNCTIONS ====================
def add_to_cart(item_name):
    """Add item to cart or increase quantity"""
    if item_name in cart:
        cart[item_name] += 1
    else:
        cart[item_name] = 1
    update_cart_display()
    update_live_preview()
    show_notification(f"✓ {item_name} added to cart", "success")

def remove_from_cart(item_name):
    """Remove item from cart"""
    if item_name in cart:
        del cart[item_name]
        update_cart_display()
        update_live_preview()
        show_notification(f"✓ {item_name} removed", "info")

def update_quantity(item_name, change):
    """Update cart item quantity"""
    if item_name in cart:
        new_qty = cart[item_name] + change
        if new_qty <= 0:
            remove_from_cart(item_name)
        else:
            cart[item_name] = new_qty
            update_cart_display()
            update_live_preview()

def clear_cart():
    """Empty the cart"""
    if not cart:
        messagebox.showinfo("Empty Cart", "Cart is already empty!")
        return
    
    if messagebox.askyesno("Clear Cart", "Remove all items from cart?"):
        cart.clear()
        update_cart_display()
        update_live_preview()
        show_notification("Cart cleared", "info")

def generate_bill():
    """Generate final bill with all details"""
    if not cart:
        messagebox.showwarning("Empty Cart", "Please add items to cart first!")
        return
    
    customer_name = customer_entry.get().strip() or "Walk-in Customer"
    customer_phone = phone_entry.get().strip() or "N/A"
    payment_method = payment_var.get()
    
    bill_num = generate_bill_number()
    totals = calculate_totals()
    timestamp = datetime.now()
    
    # Generate receipt
    receipt_text.config(state=NORMAL)
    receipt_text.delete(1.0, END)
    
    # Header
    receipt_text.insert(END, "═" * 45 + "\n", "header")
    receipt_text.insert(END, "         🛒 SUPER SHOP BILLING SYSTEM\n", "header")
    receipt_text.insert(END, "═" * 45 + "\n", "header")
    receipt_text.insert(END, "\n")
    
    # Bill details
    receipt_text.insert(END, f"  Invoice No:     {bill_num}\n", "invoice")
    receipt_text.insert(END, f"  Date:           {timestamp.strftime('%d-%b-%Y %I:%M %p')}\n", "info")
    receipt_text.insert(END, f"  Customer:       {customer_name}\n", "info")
    receipt_text.insert(END, f"  Phone:          {customer_phone}\n", "info")
    receipt_text.insert(END, f"  Payment:        {payment_method}\n", "info")
    receipt_text.insert(END, "\n")
    receipt_text.insert(END, "─" * 45 + "\n", "line")
    
    # Items table header
    receipt_text.insert(END, f"  {'ITEM':<18} {'QTY':>5} {'PRICE':>8} {'TOTAL':>10}\n", "table_header")
    receipt_text.insert(END, "─" * 45 + "\n", "line")
    
    # Items
    for item, qty in cart.items():
        price = items[item]
        total = price * qty
        receipt_text.insert(END, f"  {item:<18} {qty:>5} {price:>8} {total:>10}\n", "item")
    
    receipt_text.insert(END, "─" * 45 + "\n", "line")
    
    # Totals
    receipt_text.insert(END, f"  {'Subtotal:':<30} {format_currency(totals['subtotal']):>14}\n", "subtotal")
    
    if totals['discount'] > 0:
        receipt_text.insert(END, f"  {'Discount (' + str(totals['discount_percent']) + '%):':<30} {format_currency(-totals['discount']):>14}\n", "discount")
    
    receipt_text.insert(END, f"  {'After Discount:':<30} {format_currency(totals['after_discount']):>14}\n", "subtotal")
    receipt_text.insert(END, f"  {'GST (18%):':<30} {format_currency(totals['gst']):>14}\n", "tax")
    receipt_text.insert(END, "═" * 45 + "\n", "line")
    receipt_text.insert(END, f"  {'GRAND TOTAL:':<30} {format_currency(totals['final_total']):>14}\n", "total")
    receipt_text.insert(END, "═" * 45 + "\n", "line")
    
    # Footer
    receipt_text.insert(END, "\n")
    receipt_text.insert(END, "       Thank you for shopping with us!\n", "footer")
    receipt_text.insert(END, "          Visit again soon! 😊\n", "footer")
    
    receipt_text.config(state=DISABLED)
    
    # Save to history
    transaction_history.append({
        'bill_number': bill_num,
        'timestamp': timestamp,
        'customer': customer_name,
        'items': cart.copy(),
        'total': totals['final_total']
    })
    
    # Enable buttons
    save_btn.config(state=NORMAL)
    print_btn.config(state=NORMAL)
    
    show_notification(f"✓ Bill generated: {bill_num}", "success")

def save_receipt():
    """Save receipt to file"""
    content = receipt_text.get(1.0, END).strip()
    if not content or "Thank you" not in content:
        messagebox.showwarning("No Receipt", "Generate a bill first!")
        return
    
    # Auto-generate filename
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"Receipt_{timestamp}.txt"
    
    try:
        # Save to Receipts folder
        if not os.path.exists("Receipts"):
            os.makedirs("Receipts")
        
        filepath = os.path.join("Receipts", filename)
        with open(filepath, "w", encoding="utf-8") as file:
            file.write(content)
        
        messagebox.showinfo("✅ Saved", f"Receipt saved as:\n{filename}")
        show_notification(f"✓ Saved: {filename}", "success")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to save:\n{str(e)}")

def print_receipt():
    """Print receipt (simulation)"""
    content = receipt_text.get(1.0, END).strip()
    if not content or "Thank you" not in content:
        messagebox.showwarning("No Receipt", "Generate a bill first!")
        return
    
    # In real app, this would send to printer
    messagebox.showinfo("🖨️ Print", "Receipt sent to printer!\n(Simulation mode)")
    show_notification("✓ Receipt printed", "success")

def new_transaction():
    """Start fresh transaction"""
    if cart and not messagebox.askyesno("New Transaction", "Clear current cart and start new?"):
        return
    
    cart.clear()
    customer_entry.delete(0, END)
    phone_entry.delete(0, END)
    payment_var.set("Cash")
    
    receipt_text.config(state=NORMAL)
    receipt_text.delete(1.0, END)
    receipt_text.config(state=DISABLED)
    
    update_cart_display()
    update_live_preview()
    
    save_btn.config(state=DISABLED)
    print_btn.config(state=DISABLED)
    
    show_notification("✓ Ready for new transaction", "info")

# ==================== PRODUCT MANAGEMENT ====================
def add_product():
    """Add new product to inventory"""
    def save_product():
        name = name_entry.get().strip()
        price = price_entry.get().strip()
        
        if not name or not price:
            messagebox.showwarning("Input Error", "Fill all fields!")
            return
        
        try:
            items[name] = int(price)
            refresh_products()
            add_window.destroy()
            show_notification(f"✓ Product '{name}' added", "success")
        except:
            messagebox.showerror("Error", "Price must be a number!")
    
    add_window = Toplevel(root)
    add_window.title("Add Product")
    add_window.geometry("350x200")
    add_window.configure(bg="white")
    add_window.resizable(False, False)
    
    Label(add_window, text="➕ Add New Product", font=("Arial", 14, "bold"), 
          bg="white", fg="#27ae60").pack(pady=20)
    
    frame = Frame(add_window, bg="white")
    frame.pack(pady=10)
    
    Label(frame, text="Product Name:", bg="white", font=("Arial", 10)).grid(row=0, column=0, padx=10, pady=10, sticky=W)
    name_entry = Entry(frame, font=("Arial", 11), width=20, relief=SOLID, bd=1)
    name_entry.grid(row=0, column=1, padx=10, pady=10)
    
    Label(frame, text="Price (Rs):", bg="white", font=("Arial", 10)).grid(row=1, column=0, padx=10, pady=10, sticky=W)
    price_entry = Entry(frame, font=("Arial", 11), width=20, relief=SOLID, bd=1)
    price_entry.grid(row=1, column=1, padx=10, pady=10)
    
    Button(add_window, text="Add Product", command=save_product, bg="#27ae60", fg="white",
           font=("Arial", 10, "bold"), cursor="hand2", relief=FLAT, padx=20, pady=8).pack(pady=10)

def view_history():
    """View transaction history"""
    history_window = Toplevel(root)
    history_window.title("Transaction History")
    history_window.geometry("700x500")
    history_window.configure(bg="white")
    
    Label(history_window, text="📊 Transaction History", font=("Arial", 16, "bold"),
          bg="white", fg="#2c3e50").pack(pady=20)
    
    if not transaction_history:
        Label(history_window, text="No transactions yet!", font=("Arial", 12),
              bg="white", fg="#95a5a6").pack(pady=50)
        return
    
    # Create treeview
    tree_frame = Frame(history_window, bg="white")
    tree_frame.pack(fill=BOTH, expand=True, padx=20, pady=10)
    
    scrollbar = Scrollbar(tree_frame)
    scrollbar.pack(side=RIGHT, fill=Y)
    
    tree = ttk.Treeview(tree_frame, columns=("Bill", "Date", "Customer", "Amount"), 
                        show="headings", yscrollcommand=scrollbar.set)
    scrollbar.config(command=tree.yview)
    
    tree.heading("Bill", text="Bill Number")
    tree.heading("Date", text="Date & Time")
    tree.heading("Customer", text="Customer")
    tree.heading("Amount", text="Amount")
    
    tree.column("Bill", width=150)
    tree.column("Date", width=200)
    tree.column("Customer", width=150)
    tree.column("Amount", width=120)
    
    for txn in reversed(transaction_history):
        tree.insert("", END, values=(
            txn['bill_number'],
            txn['timestamp'].strftime("%d-%b-%Y %I:%M %p"),
            txn['customer'],
            format_currency(txn['total'])
        ))
    
    tree.pack(fill=BOTH, expand=True)

# ==================== UI UPDATE FUNCTIONS ====================
def update_cart_display():
    """Update cart items display"""
    for widget in cart_frame.winfo_children():
        widget.destroy()
    
    if not cart:
        Label(cart_frame, text="🛒 Cart is empty", font=("Arial", 12),
              bg="white", fg="#95a5a6").pack(pady=50)
        return
    
    for idx, (item, qty) in enumerate(cart.items()):
        item_frame = Frame(cart_frame, bg="#f8f9fa" if idx % 2 == 0 else "white", 
                          relief=FLAT, bd=1)
        item_frame.pack(fill=X, padx=5, pady=3)
        
        # Item info
        Label(item_frame, text=item, font=("Arial", 11, "bold"), 
              bg=item_frame["bg"], anchor=W, width=15).pack(side=LEFT, padx=10, pady=8)
        
        price = items[item]
        Label(item_frame, text=f"Rs {price}", font=("Arial", 10), 
              bg=item_frame["bg"], fg="#7f8c8d", width=8).pack(side=LEFT)
        
        # Quantity controls
        qty_frame = Frame(item_frame, bg=item_frame["bg"])
        qty_frame.pack(side=LEFT, padx=10)
        
        Button(qty_frame, text="−", command=lambda i=item: update_quantity(i, -1),
               font=("Arial", 10, "bold"), width=2, bg="#e74c3c", fg="white",
               relief=FLAT, cursor="hand2").pack(side=LEFT, padx=2)
        
        Label(qty_frame, text=str(qty), font=("Arial", 11, "bold"),
              bg=item_frame["bg"], width=3).pack(side=LEFT, padx=5)
        
        Button(qty_frame, text="+", command=lambda i=item: update_quantity(i, 1),
               font=("Arial", 10, "bold"), width=2, bg="#27ae60", fg="white",
               relief=FLAT, cursor="hand2").pack(side=LEFT, padx=2)
        
        # Total
        total = price * qty
        Label(item_frame, text=f"Rs {total}", font=("Arial", 11, "bold"),
              bg=item_frame["bg"], fg="#2c3e50", width=10).pack(side=LEFT, padx=10)
        
        # Remove button
        Button(item_frame, text="🗑️", command=lambda i=item: remove_from_cart(i),
               font=("Arial", 10), bg=item_frame["bg"], fg="#e74c3c",
               relief=FLAT, cursor="hand2", bd=0).pack(side=RIGHT, padx=10)

def update_live_preview():
    """Update live total preview"""
    if not cart:
        live_total_label.config(text="Rs 0.00")
        items_count_label.config(text="0 items")
        return
    
    totals = calculate_totals()
    live_total_label.config(text=format_currency(totals['final_total']))
    items_count_label.config(text=f"{sum(cart.values())} items")

def refresh_products():
    """Refresh product grid"""
    for widget in products_container.winfo_children():
        widget.destroy()
    
    row, col = 0, 0
    for item, price in items.items():
        product_card = Frame(products_container, bg="white", relief=SOLID, 
                            bd=1, highlightthickness=2, highlightbackground="#ecf0f1")
        product_card.grid(row=row, column=col, padx=8, pady=8, sticky="nsew")
        
        # Product icon
        Label(product_card, text="📦", font=("Arial", 32), bg="white").pack(pady=10)
        
        # Product name
        Label(product_card, text=item, font=("Arial", 12, "bold"),
              bg="white", fg="#2c3e50").pack()
        
        # Price
        Label(product_card, text=format_currency(price), font=("Arial", 14, "bold"),
              bg="white", fg="#27ae60").pack(pady=5)
        
        # Add button
        Button(product_card, text="➕ Add to Cart", 
               command=lambda i=item: add_to_cart(i),
               bg="#3498db", fg="white", font=("Arial", 9, "bold"),
               relief=FLAT, cursor="hand2", padx=15, pady=6).pack(pady=10)
        
        col += 1
        if col > 2:  # 3 columns
            col = 0
            row += 1

def show_notification(message, type="info"):
    """Show temporary notification"""
    colors = {
        "success": "#27ae60",
        "error": "#e74c3c",
        "info": "#3498db",
        "warning": "#f39c12"
    }
    
    notif = Label(root, text=message, font=("Arial", 10, "bold"),
                 bg=colors.get(type, "#3498db"), fg="white",
                 padx=20, pady=10)
    notif.place(relx=0.5, rely=0.05, anchor=CENTER)
    
    root.after(2000, notif.destroy)

# ==================== MAIN WINDOW ====================
root = Tk()
root.title("Super Shop - Professional Billing System")
root.geometry("1400x850")
root.configure(bg="#ecf0f1")
root.state('zoomed')  # Maximize window

# ==================== HEADER ====================
header = Frame(root, bg="#2c3e50", height=70)
header.pack(fill=X)
header.pack_propagate(False)

Label(header, text="🛒", font=("Arial", 32), bg="#2c3e50", fg="white").pack(side=LEFT, padx=20)
Label(header, text="SUPER SHOP", font=("Arial", 24, "bold"), bg="#2c3e50", fg="white").pack(side=LEFT)
Label(header, text="Professional Billing System", font=("Arial", 11), 
      bg="#2c3e50", fg="#ecf0f1").pack(side=LEFT, padx=10)

# Header buttons
Button(header, text="📊 History", command=view_history, bg="#34495e", fg="white",
       font=("Arial", 10, "bold"), relief=FLAT, cursor="hand2", padx=15, pady=8).pack(side=RIGHT, padx=10)
Button(header, text="➕ Add Product", command=add_product, bg="#34495e", fg="white",
       font=("Arial", 10, "bold"), relief=FLAT, cursor="hand2", padx=15, pady=8).pack(side=RIGHT, padx=5)

# ==================== MAIN CONTENT ====================
main = Frame(root, bg="#ecf0f1")
main.pack(fill=BOTH, expand=True, padx=10, pady=10)

# ==================== LEFT: PRODUCTS ====================
left_panel = Frame(main, bg="white", relief=SOLID, bd=1)
left_panel.grid(row=0, column=0, sticky="nsew", padx=(0, 5))

Label(left_panel, text="📦 Products", font=("Arial", 16, "bold"),
      bg="#3498db", fg="white", pady=15).pack(fill=X)

products_scroll = Frame(left_panel, bg="white")
products_scroll.pack(fill=BOTH, expand=True, padx=10, pady=10)

products_container = Frame(products_scroll, bg="white")
products_container.pack(fill=BOTH, expand=True)

# Configure grid
for i in range(3):
    products_container.columnconfigure(i, weight=1, minsize=180)

refresh_products()

# ==================== MIDDLE: CART ====================
middle_panel = Frame(main, bg="white", relief=SOLID, bd=1)
middle_panel.grid(row=0, column=1, sticky="nsew", padx=5)

cart_header = Frame(middle_panel, bg="#e67e22")
cart_header.pack(fill=X)
Label(cart_header, text="🛒 Shopping Cart", font=("Arial", 16, "bold"),
      bg="#e67e22", fg="white", pady=15).pack()

# Cart items
cart_scroll = Frame(middle_panel, bg="white")
cart_scroll.pack(fill=BOTH, expand=True, padx=5, pady=5)

canvas = Canvas(cart_scroll, bg="white", highlightthickness=0)
scrollbar = Scrollbar(cart_scroll, orient=VERTICAL, command=canvas.yview)
cart_frame = Frame(canvas, bg="white")

cart_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
canvas.create_window((0, 0), window=cart_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side=LEFT, fill=BOTH, expand=True)
scrollbar.pack(side=RIGHT, fill=Y)

update_cart_display()

# Cart actions
cart_actions = Frame(middle_panel, bg="white", pady=10)
cart_actions.pack(fill=X, padx=10)

Button(cart_actions, text="🗑️ Clear Cart", command=clear_cart, bg="#e74c3c", fg="white",
       font=("Arial", 10, "bold"), relief=FLAT, cursor="hand2", padx=20, pady=8).pack(fill=X)

# Live total
live_total_frame = Frame(middle_panel, bg="#ecf0f1", pady=15)
live_total_frame.pack(fill=X, padx=10, pady=(0, 10))

items_count_label = Label(live_total_frame, text="0 items", font=("Arial", 10),
                          bg="#ecf0f1", fg="#7f8c8d")
items_count_label.pack()

Label(live_total_frame, text="Total Amount", font=("Arial", 10),
      bg="#ecf0f1", fg="#7f8c8d").pack()

live_total_label = Label(live_total_frame, text="Rs 0.00", font=("Arial", 20, "bold"),
                         bg="#ecf0f1", fg="#27ae60")
live_total_label.pack()

# ==================== RIGHT: BILLING ====================
right_panel = Frame(main, bg="white", relief=SOLID, bd=1)
right_panel.grid(row=0, column=2, sticky="nsew", padx=(5, 0))

Label(right_panel, text="🧾 Billing", font=("Arial", 16, "bold"),
      bg="#9b59b6", fg="white", pady=15).pack(fill=X)

# Customer details
details_frame = Frame(right_panel, bg="white", padx=15, pady=15)
details_frame.pack(fill=X)

Label(details_frame, text="Customer Details", font=("Arial", 12, "bold"),
      bg="white", fg="#2c3e50").grid(row=0, column=0, columnspan=2, sticky=W, pady=(0, 10))

Label(details_frame, text="Name:", bg="white", font=("Arial", 10)).grid(row=1, column=0, sticky=W, pady=5)
customer_entry = Entry(details_frame, font=("Arial", 11), width=25, relief=SOLID, bd=1)
customer_entry.grid(row=1, column=1, pady=5, sticky=EW)

Label(details_frame, text="Phone:", bg="white", font=("Arial", 10)).grid(row=2, column=0, sticky=W, pady=5)
phone_entry = Entry(details_frame, font=("Arial", 11), width=25, relief=SOLID, bd=1)
phone_entry.grid(row=2, column=1, pady=5, sticky=EW)

Label(details_frame, text="Payment:", bg="white", font=("Arial", 10)).grid(row=3, column=0, sticky=W, pady=5)
payment_var = StringVar(value="Cash")
payment_menu = ttk.Combobox(details_frame, textvariable=payment_var, 
                           values=["Cash", "Card", "UPI", "Net Banking"],
                           font=("Arial", 11), width=23, state="readonly")
payment_menu.grid(row=3, column=1, pady=5, sticky=EW)

details_frame.columnconfigure(1, weight=1)

# Receipt display
receipt_frame = Frame(right_panel, bg="#f8f9fa", padx=10, pady=10)
receipt_frame.pack(fill=BOTH, expand=True, padx=10, pady=10)

receipt_text = Text(receipt_frame, font=("Courier New", 9), wrap=WORD,
                   relief=FLAT, bg="white", fg="#2c3e50", padx=10, pady=10)
receipt_text.pack(fill=BOTH, expand=True)
receipt_text.config(state=DISABLED)

# Text tags
receipt_text.tag_config("header", foreground="#2c3e50", font=("Courier New", 10, "bold"))
receipt_text.tag_config("invoice", foreground="#e74c3c", font=("Courier New", 9, "bold"))
receipt_text.tag_config("info", foreground="#34495e", font=("Courier New", 9))
receipt_text.tag_config("line", foreground="#bdc3c7")
receipt_text.tag_config("table_header", foreground="#2c3e50", font=("Courier New", 9, "bold"))
receipt_text.tag_config("item", foreground="#2c3e50", font=("Courier New", 9))
receipt_text.tag_config("subtotal", foreground="#7f8c8d", font=("Courier New", 9))
receipt_text.tag_config("discount", foreground="#e74c3c", font=("Courier New", 9, "bold"))
receipt_text.tag_config("tax", foreground="#3498db", font=("Courier New", 9))
receipt_text.tag_config("total", foreground="#27ae60", font=("Courier New", 11, "bold"))
receipt_text.tag_config("footer", foreground="#95a5a6", font=("Courier New", 9, "italic"))

# Action buttons
button_frame = Frame(right_panel, bg="white", pady=15)
button_frame.pack(fill=X, padx=10)

Button(button_frame, text="🧮 Generate Bill", command=generate_bill, bg="#3498db", fg="white",
       font=("Arial", 11, "bold"), relief=FLAT, cursor="hand2", pady=10).pack(fill=X, pady=3)

save_btn = Button(button_frame, text="💾 Save Receipt", command=save_receipt, bg="#27ae60", fg="white",
                  font=("Arial", 11, "bold"), relief=FLAT, cursor="hand2", pady=10, state=DISABLED)
save_btn.pack(fill=X, pady=3)

print_btn = Button(button_frame, text="🖨️ Print Receipt", command=print_receipt, bg="#16a085", fg="white",
                   font=("Arial", 11, "bold"), relief=FLAT, cursor="hand2", pady=10, state=DISABLED)
print_btn.pack(fill=X, pady=3)

Button(button_frame, text="🔄 New Transaction", command=new_transaction, bg="#95a5a6", fg="white",
       font=("Arial", 11, "bold"), relief=FLAT, cursor="hand2", pady=10).pack(fill=X, pady=3)

# Configure grid weights
main.columnconfigure(0, weight=2)  # Products
main.columnconfigure(1, weight=1)  # Cart
main.columnconfigure(2, weight=2)  # Billing
main.rowconfigure(0, weight=1)

root.mainloop()
