# Case Study 7: Retail Billing with Multiple Discount Rules
# Syllabus topics: Tuples, Lists, Conditionals, Loops, Arithmetic Operators, String Formatting

cart = [
    ("ITM101", "Organic Rice 5kg", "Grocery", 650.0, 2),
    ("ITM205", "Denim Jacket", "Apparel", 2400.0, 2),
    ("ITM309", "Smart Watch", "Electronics", 5500.0, 2),
    ("ITM112", "Olive Oil 1L", "Grocery", 900.0, 1)
]

MAX_DISCOUNT_CAP = 2000.0
subtotal = 0.0
total_tax = 0.0

print("=" * 84)
print("MEGA MART RETAIL TAX INVOICE")
print("=" * 84)
print(f"{'Code':<8}{'Product':<22}{'Category':<13}{'Qty':<5}{'Price':<10}{'Tax':<10}{'Line Total':<12}")
print("-" * 84)

for item in cart:
    code, name, category, price, qty = item
    base_amount = price * qty

    if category == "Grocery":
        tax_rate = 0.05
    elif category == "Apparel":
        tax_rate = 0.12
    else:
        tax_rate = 0.18

    item_tax = base_amount * tax_rate
    line_total = base_amount + item_tax

    subtotal += base_amount
    total_tax += item_tax

    print(f"{code:<8}{name:<22}{category:<13}{qty:<5}{base_amount:<10.2f}{item_tax:<10.2f}{line_total:<12.2f}")

# Threshold discount calculation
if subtotal >= 10000.0:
    disc_pct = 15.0
elif subtotal >= 5000.0:
    disc_pct = 8.0
else:
    disc_pct = 0.0

raw_discount = subtotal * (disc_pct / 100.0)
capped = False
if raw_discount > MAX_DISCOUNT_CAP:
    applied_discount = MAX_DISCOUNT_CAP
    capped = True
else:
    applied_discount = raw_discount

grand_total = subtotal - applied_discount + total_tax

print("-" * 84)
print(f"{'Pre-Tax Subtotal:':<68} Rs {subtotal:>10.2f}")
print(f"{'Total Category GST:':<68} Rs {total_tax:>10.2f}")
print(f"{'Threshold Discount (' + str(disc_pct) + '%):':<68}-Rs {applied_discount:>10.2f}")
if capped:
    print(f"  * Note: Raw discount Rs {raw_discount:.2f} capped at maximum concession limit of Rs {MAX_DISCOUNT_CAP:.2f}")
print("=" * 84)
print(f"{'GRAND TOTAL PAYABLE:':<68} Rs {grand_total:>10.2f}")
print("=" * 84)
