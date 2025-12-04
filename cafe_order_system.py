# -------------------------------------------
# Café Management System - Python Mini Project (With GST)
# -------------------------------------------

# Menu dictionary (item: price)
MENU = {
    "coffee": 50,
    "tea": 30,
    "sandwich": 120,
    "burger": 150,
    "pizza": 250,
    "pasta": 180,
    "cold drink": 40,
    "fries": 70
}

GST_RATE = 0.08   # 8% GST


# Function to display the menu
def show_menu():
    print("\n------ Café Menu ------")
    for item, price in MENU.items():
        print(f"{item.title()} : ₹{price}")
    print("------------------------")


# Function to take order
def take_order():
    order_list = []
    total_amount = 0

    while True:
        show_menu()
        item = input("What would you like to have? ").lower()

        if item not in MENU:
            print("❌ Item not found! Please choose from the menu.")
            continue

        quantity = int(input(f"How many {item} do you want? "))

        price = MENU[item] * quantity
        total_amount += price

        order_list.append((item, quantity, price))

        print(f"Added {quantity} x {item.title()} (₹{price}) to your bill.")
        print(f"Current Total: ₹{total_amount}")

        choice = input("Want to add more? (yes/no): ").lower()
        if choice == "no":
            break

    return order_list, total_amount


# Function to calculate GST
def calculate_gst(total):
    gst_amount = total * GST_RATE
    grand_total = total + gst_amount
    return gst_amount, grand_total


# Function to generate receipt
def generate_bill(order_list, total):
    gst_amount, grand_total = calculate_gst(total)

    print("\n=========== BILL RECEIPT ===========")
    for item, qty, price in order_list:
        print(f"{item.title()}  x{qty}  --> ₹{price}")

    print("-------------------------------------")
    print(f"Subtotal         : ₹{total}")
    print(f"GST (8%)         : ₹{gst_amount:.2f}")
    print("-------------------------------------")
    print(f"Grand Total      : ₹{grand_total:.2f}")
    print("Thank you for visiting our café! ☕")
    print("=====================================\n")


# MAIN PROGRAM
def cafe_management_system():
    print("=====================================")
    print("      Welcome to Python Café ☕       ")
    print("=====================================")

    order_list, total = take_order()
    generate_bill(order_list, total)


# Run the program
cafe_management_system()
