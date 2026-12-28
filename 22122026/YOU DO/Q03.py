# Q3: Checkout script (checkout.py)
import discounts

amount = float(input("Amount = "))

if amount < 0:
    print("Amount cannot be negative.")
else:
    print(f"Final price = {discounts.final_price(amount):.2f}")
