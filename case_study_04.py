
## 1. Problem Statement
Process multiple products, quantities, category-specific taxes, threshold discounts, and maximum concession limits to generate an itemized invoice.

## 2. Objectives
- Compute line-item costs and category-specific GST taxes (Groceries 5%, Electronics 18%, Apparel 12%).
- Apply tiered cart-value discounts while enforcing a strict maximum concession cap.
- Generate a formatted retail tax invoice.

## 3. Assumptions
- Cart item tuple: (item_code, item_name, category, unit_price, quantity).
- Tax rates: Grocery = 5%, Apparel = 12%, Electronics = 18%.
- Threshold discount on pre-tax subtotal: >= Rs 10,000 gets 15% off; >= Rs 5,000 gets 8% off; < Rs 5,000 gets 0%.
- Maximum concession limit is capped at Rs 2,000.

## 4. Algorithm
1. Initialize list of purchased product tuples.
2. Loop over each product, unpack fields, compute base amount `unit_price * quantity`, and look up category tax rate.
3. Accumulate `subtotal` and `total_tax`.
4. Determine discount percentage from `subtotal` thresholds.
5. Compute `discount_amount = subtotal * discount_rate`; cap at Rs 2,000 if exceeded.
6. Calculate `grand_total = subtotal - discount_amount + total_tax`.
7. Print formatted itemized tax invoice.

## 5. Flowchart
```
[Start]
   |
   v
[Load Cart Item Tuples]
   |
   v
[Loop: Each Item] --Done--> [Check Subtotal Thresholds for Discount]
   |                                           |
   v                                           v
[Compute Base & Category GST]          <Discount > Rs 2000 Cap?>
   |                                      | Yes              | No
   v                                      v                  v
[Print Line Item & Add Totals]      [Cap at Rs 2000]   [Keep Discount]
   |                                      |                  |
   +--->(Next Item)                       +--------+---------+
                                                   |
                                                   v
                                      [Compute Grand Total & Print]
                                                   |
                                                   v
                                                 [End]
```

## 6. Pseudocode
```
BEGIN
  SET cart = [("P01", "Wireless Headphones", "Electronics", 4500, 2), ...]
  SET subtotal = 0, total_tax = 0
  FOR EACH item IN cart DO
    UNPACK code, name, cat, price, qty FROM item
    SET base = price * qty
    SET rate = 0.05 IF cat == "Grocery" ELSE (0.12 IF cat == "Apparel" ELSE 0.18)
    SET tax = base * rate
    SET subtotal = subtotal + base
    SET total_tax = total_tax + tax
    PRINT line item
  END FOR
  SET disc_rate = 0.15 IF subtotal >= 10000 ELSE (0.08 IF subtotal >= 5000 ELSE 0.0)
  SET discount = MIN(subtotal * disc_rate, 2000.0)
  SET grand_total = subtotal - discount + total_tax
  PRINT summary
END
```

## 7. Python Source Code
```python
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
```

## 8. Test Cases
| Test Case | Condition Tested | Expected Result |
| :--- | :--- | :--- |
| TC-01 (Category Tax) | Grocery (5%), Apparel (12%), Electronics (18%) | Taxes: Rs 110, Rs 576, Rs 1980 |
| TC-02 (Concession Cap) | Subtotal = Rs 18,000 -> 15% = Rs 2,700 (> Rs 2,000 cap) | Discount capped at Rs 2,000.00 |
| TC-03 (Grand Total) | 18000 - 2000 + 2666 | Rs 18,666.00 |

## 9. Output
```
====================================================================================
MEGA MART RETAIL TAX INVOICE
====================================================================================
Code    Product               Category     Qty  Price     Tax       Line Total  
------------------------------------------------------------------------------------
ITM101  Organic Rice 5kg      Grocery      2    1300.00   65.00     1365.00     
ITM205  Denim Jacket          Apparel      2    4800.00   576.00    5376.00     
ITM309  Smart Watch           Electronics  2    11000.00  1980.00   12980.00    
ITM112  Olive Oil 1L          Grocery      1    900.00    45.00     945.00      
------------------------------------------------------------------------------------
Pre-Tax Subtotal:                                                    Rs   18000.00
Total Category GST:                                                  Rs    2666.00
Threshold Discount (15.0%):                                         -Rs    2000.00
  * Note: Raw discount Rs 2700.00 capped at maximum concession limit of Rs 2000.00
====================================================================================
GRAND TOTAL PAYABLE:                                                 Rs   18666.00
====================================================================================
```

## 10. Conclusion
The retail billing engine handles multi-category taxation and capped promotional discounts accurately, producing a transparent customer invoice.
