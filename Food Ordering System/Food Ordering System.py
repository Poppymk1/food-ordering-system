import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

# =========================================================
# FOOD DATA (DATABASE)
# This is a list of dictionaries storing menu items.
# Each item has:
# - name: food name
# - price: cost in PKR
# - category: type of food
# - time: estimated delivery time
# =========================================================
foods = [
    {"name":"Pizza","price":800,"category":"Fast Food","time":"30 mins"},
    {"name":"Burger","price":450,"category":"Fast Food","time":"20 mins"},
    {"name":"Biryani","price":350,"category":"Pakistani","time":"25 mins"},
    {"name":"Pasta","price":650,"category":"Italian","time":"35 mins"},
    {"name":"Fries","price":250,"category":"Snacks","time":"15 mins"},
    {"name":"Sandwich","price":300,"category":"Fast Food","time":"20 mins"},
    {"name":"Karahi","price":1200,"category":"Pakistani","time":"45 mins"},
    {"name":"BBQ","price":900,"category":"Pakistani","time":"40 mins"}
]

# =========================================================
# ORDER HISTORY STORAGE
# This keeps track of items already ordered by the user.
# Used to prevent duplicate ordering warnings.
# =========================================================
ordered_items = set()

# =========================================================
# MAIN WINDOW SETUP
# Creates the main application window using Tkinter.
# =========================================================
root = tk.Tk()
root.title("Foodpanda Food Ordering System")
root.geometry("950x650")
root.configure(bg="#fff5f8")

# =========================================================
# HEADER SECTION
# Displays the title banner at the top of the app.
# =========================================================
header = tk.Label(
    root,
    text="Foodpanda Food Ordering System",
    font=("Helvetica", 24, "bold"),
    bg="#e21b70",
    fg="white",
    pady=15
)
header.pack(fill="x")

# =========================================================
# CONTROLS SECTION (SEARCH + FILTER)
# - search_var: stores search text
# - price_var: stores selected price filter
# =========================================================
search_var = tk.StringVar()
price_var = tk.StringVar(value="All")

control = tk.Frame(root, bg="#fff5f8")
control.pack(pady=10)

# Search bar for filtering food by name
tk.Entry(control, textvariable=search_var, width=30, font=("Arial", 11)).grid(row=0, column=0, padx=10)

# Dropdown menu for price filtering
price_dropdown = ttk.Combobox(control, textvariable=price_var, state="readonly")
price_dropdown["values"] = ("All", "Below 500", "Above 500")
price_dropdown.grid(row=0, column=1, padx=10)

# =========================================================
# SCROLLABLE AREA SETUP
# Used to display food cards in a scrollable frame.
# Canvas allows scrolling of multiple widgets.
# =========================================================
container = tk.Frame(root, bg="#fff5f8")
container.pack(fill="both", expand=True)

canvas = tk.Canvas(container, bg="#fff5f8", highlightthickness=0)
scrollbar = tk.Scrollbar(container, orient="vertical", command=canvas.yview)

scrollable_frame = tk.Frame(canvas, bg="#fff5f8")

canvas_window = canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# =========================================================
# FIX FOR CENTERING CONTENT INSIDE CANVAS
# Adjusts width dynamically when window resizes.
# =========================================================
def resize_canvas(event):
    canvas.itemconfig(canvas_window, width=event.width)

canvas.bind("<Configure>", resize_canvas)

# Updates scrollable region whenever content changes
def update_scrollregion(event):
    canvas.configure(scrollregion=canvas.bbox("all"))

scrollable_frame.bind("<Configure>", update_scrollregion)

# =========================================================
# ORDER FUNCTION
# Called when user clicks "Order Now"
# - Checks if item was already ordered
# - If yes → asks user for confirmation
# - If no → confirms order
# =========================================================
def order_food(name):
    global ordered_items

    if name in ordered_items:
        again = messagebox.askyesno(
            "Already Ordered",
            f"You already ordered {name}.\nDo you want to order it again?"
        )
        if not again:
            return

    ordered_items.add(name)
    messagebox.showinfo("Order Confirmed", f"You ordered {name} 🍽️")

# =========================================================
# DISPLAY FUNCTION
# Creates food cards dynamically and shows them in grid form.
# Each row shows 3 food items.
# =========================================================
def display_food(items):
    for widget in scrollable_frame.winfo_children():
        widget.destroy()

    wrapper = tk.Frame(scrollable_frame, bg="#fff5f8")
    wrapper.pack(fill="both", expand=True)

    for i in range(0, len(items), 3):
        row = tk.Frame(wrapper, bg="#fff5f8")
        row.pack(pady=15)

        group = items[i:i+3]

        for food in group:
            # Card UI for each food item
            card = tk.Frame(
                row,
                bg="white",
                bd=2,
                relief="groove",
                padx=15,
                pady=15
            )

            card.pack(side="left", padx=20)

            # Food details
            tk.Label(card, text=food["name"], font=("Arial", 13, "bold"), bg="white").pack()
            tk.Label(card, text=f"Price: {food['price']} PKR", bg="white").pack()
            tk.Label(card, text=f"Category: {food['category']}", bg="white").pack()
            tk.Label(card, text=f"Delivery Time: {food['time']}", fg="green", bg="white").pack()

            # Order button
            btn = tk.Button(
                card,
                text="Order Now",
                bg="#e21b70",
                fg="white",
                activebackground="#c2185b",
                relief="flat",
                cursor="hand2",
                command=lambda n=food["name"]: order_food(n)
            )
            btn.pack(pady=8)

            # Hover effects for better UI experience
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg="#c2185b"))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg="#e21b70"))

# =========================================================
# FILTER FUNCTION
# Filters food based on:
# - search text
# - price range dropdown
# Automatically updates UI when user types or selects filter
# =========================================================
def filter_food(*args):
    text = search_var.get().lower()
    price = price_var.get()

    result = []

    for food in foods:
        if text in food["name"].lower():

            if price == "Below 500" and food["price"] >= 500:
                continue
            if price == "Above 500" and food["price"] < 500:
                continue

            result.append(food)

    display_food(result)

# Trigger filtering when user types or changes dropdown
search_var.trace("w", filter_food)
price_dropdown.bind("<<ComboboxSelected>>", filter_food)

# =========================================================
# INITIAL LOAD
# Shows all food items when app starts
# =========================================================
display_food(foods)

# =========================================================
# FOOTER SECTION
# Displays project info at bottom of window
# =========================================================
footer = tk.Label(
    root,
    text="HCI Project - Food Ordering System",
    bg="#e21b70",
    fg="white",
    pady=8
)
footer.pack(side="bottom", fill="x")

# Start the GUI event loop (runs the app)
root.mainloop()