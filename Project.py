from datetime import datetime

# Get the current day from the OS
current_day = datetime.now().strftime("%A")

print(f"Today is {current_day}")
print("Enter item prices and quantities. Enter 0 for quantity to finish.\n")

subtotal = 0.0

# Input loop for price and quantity
while True:
    try:
        price = float(input("Enter the item price: $"))
        quantity = int(input("Enter the quantity: "))
        if quantity == 0:
            break
        subtotal += price * quantity
    except ValueError:
        print("Invalid input. Please enter numeric values.")

print(f"\nSubtotal before discount: ${subtotal:.2f}")

discount = 0.0

# Apply discount if it's Tuesday or Wednesday and subtotal >= $50
if current_day in ["Monday", "Tuesday", "Wednesday"]:
    if subtotal >= 50:
        discount = subtotal * 0.10
        subtotal -= discount
        print(f"Discount applied (10%): -${discount:.2f}")
    else:
        difference = 50 - subtotal
        print(f"Spend ${difference:.2f} more to get a 10% discount.")

# Calculate sales tax and total
sales_tax = subtotal * 0.06
total_due = subtotal + sales_tax

# Print final amounts
print(f"Sales tax (6%): ${sales_tax:.2f}")
print(f"Total amount due: ${total_due:.2f}")
