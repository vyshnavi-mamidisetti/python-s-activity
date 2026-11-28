# Case Study 2: Progressive Electricity Billing

## 1. Problem Statement
Calculate household bills using multiple consumption slabs, fixed charges, surcharges, and rebates, then compare bills across several months and identify unusual increases.

## 2. Objectives
- Compute progressive slab-based electricity energy charges.
- Apply fixed meter rent, high-consumption surcharge, and low-usage rebate.
- Analyze multi-month consumption trends to flag month-over-month bill spikes exceeding 25%.

## 3. Assumptions
- Slabs: 0–100 units @ Rs 3.0/unit; 101–250 units @ Rs 5.0/unit; 251–500 units @ Rs 7.5/unit; >500 units @ Rs 10.0/unit.
- Fixed charge = Rs 100.0 per month.
- Rebate of 5% on energy charge if total units <= 100; Surcharge of 10% on energy charge if total units > 400.
- An increase > 25% compared to the immediately preceding month is flagged as an unusual spike.

## 4. Algorithm
1. Initialize household monthly unit consumption tuples `(month, units)`.
2. Create an empty list `monthly_bills` to store computed results.
3. For each `(month, units)` record, calculate slab-wise energy charges using conditional statements.
4. Apply 5% rebate if `units <= 100`, or 10% surcharge if `units > 400`.
5. Add Rs 100 fixed charge to get `net_bill` and store `(month, units, energy_charge, net_bill)`.
6. Loop through `monthly_bills` from index 1 to end; compute percentage change from previous month.
7. Flag months where percentage increase > 25%.
8. Print itemized monthly bills and spike alerts.

## 5. Flowchart
```
[Start]
   |
   v
[Load Monthly (Month, Units) List]
   |
   v
[Loop: Each Month] --Done--> [Loop Index 1..N-1: Compare Consecutive Bills]
   |                                            |
   v                                            v
[Calculate Progressive Slab Charges]     <Increase > 25%?>
   |                                       | Yes       | No
   v                                       v           v
[Apply Rebate / Surcharge + Fixed Fee]  [Flag Spike] [Normal]
   |                                       |           |
   +--->(Store & Next Month)               +-----+-----+
                                                 |
                                                 v
                                         [Print Report & End]
```

## 6. Pseudocode
```
BEGIN
  SET usage = [("Jan", 95), ("Feb", 180), ("Mar", 210), ("Apr", 450), ("May", 480), ("Jun", 240)]
  SET bills = []
  FOR EACH (month, units) IN usage DO
    CALCULATE slab_cost based on 100, 250, 500 thresholds
    SET adj = 0
    IF units <= 100 THEN SET adj = -0.05 * slab_cost
    ELSE IF units > 400 THEN SET adj = 0.10 * slab_cost
    SET total = slab_cost + adj + 100.0
    APPEND (month, units, total) TO bills
  END FOR
  FOR i FROM 1 TO LENGTH(bills) - 1 DO
    SET pct_change = ((bills[i][2] - bills[i-1][2]) / bills[i-1][2]) * 100
    IF pct_change > 25.0 THEN FLAG bills[i][0]
  END FOR
END
```

## 7. Python Source Code
```python
# Case Study 2: Progressive Electricity Billing
# Syllabus topics: Variables, Operators, Conditionals, Loops, Lists, Tuples, String Formatting

household_id = "HH-2026-884"
monthly_readings = [
    ("Jan", 90),
    ("Feb", 160),
    ("Mar", 185),
    ("Apr", 420),
    ("May", 460),
    ("Jun", 230)
]

fixed_charge = 100.0
bill_records = []

for month, units in monthly_readings:
    # Progressive slab computation
    if units <= 100:
        energy_cost = units * 3.0
    elif units <= 250:
        energy_cost = (100 * 3.0) + (units - 100) * 5.0
    elif units <= 500:
        energy_cost = (100 * 3.0) + (150 * 5.0) + (units - 250) * 7.5
    else:
        energy_cost = (100 * 3.0) + (150 * 5.0) + (250 * 7.5) + (units - 500) * 10.0

    # Rebate or Surcharge
    rebate = 0.0
    surcharge = 0.0
    if units <= 100:
        rebate = 0.05 * energy_cost
    elif units > 400:
        surcharge = 0.10 * energy_cost

    net_bill = energy_cost - rebate + surcharge + fixed_charge
    bill_records.append((month, units, energy_cost, rebate, surcharge, net_bill))

print("=" * 76)
print(f"ELECTRICITY BILLING & TREND REPORT | HOUSEHOLD: {household_id}")
print("=" * 76)
print(f"{'Month':<8}{'Units':<8}{'Energy(Rs)':<13}{'Rebate':<10}{'Surcharge':<12}{'Net Bill(Rs)':<14}")
print("-" * 76)

for rec in bill_records:
    m, u, ec, reb, sur, net = rec
    print(f"{m:<8}{u:<8}{ec:<13.2f}{reb:<10.2f}{sur:<12.2f}{net:<14.2f}")

print("
--- MONTH-OVER-MONTH ANOMALY DETECTION (>25% INCREASE) ---")
anomalies_found = False
for i in range(1, len(bill_records)):
    prev_m, _, _, _, _, prev_bill = bill_records[i - 1]
    curr_m, curr_u, _, _, _, curr_bill = bill_records[i]
    pct_increase = ((curr_bill - prev_bill) / prev_bill) * 100.0
    if pct_increase > 25.0:
        anomalies_found = True
        print(f"[ALERT] {prev_m} -> {curr_m}: Bill jumped from Rs {prev_bill:.2f} to Rs {curr_bill:.2f} (+{pct_increase:.1f}%)")

if not anomalies_found:
    print("No unusual billing increases detected.")
```

## 8. Test Cases
| Test Case | Input Units | Expected Calculation | Expected Result |
| :--- | :--- | :--- | :--- |
| TC-01 (Low usage rebate) | Jan: 90 units | 90*3 = 270 - 5%(13.5) + 100 | Rs 356.50 |
| TC-02 (Mid slab) | Feb: 160 units | 300 + 60*5 = 600 + 100 | Rs 700.00 (+96.4% alert) |
| TC-03 (High usage surcharge) | Apr: 420 units | 300 + 750 + 170*7.5 = 2325 + 10%(232.5) + 100 | Rs 2657.50 (+222.1% alert) |

## 9. Output
```
============================================================================
ELECTRICITY BILLING & TREND REPORT | HOUSEHOLD: HH-2026-884
============================================================================
Month   Units   Energy(Rs)   Rebate    Surcharge   Net Bill(Rs)  
----------------------------------------------------------------------------
Jan     90      270.00       13.50     0.00        356.50        
Feb     160     600.00       0.00      0.00        700.00        
Mar     185     725.00       0.00      0.00        825.00        
Apr     420     2325.00      0.00      232.50      2657.50       
May     460     2625.00      0.00      262.50      2987.50       
Jun     230     950.00       0.00      0.00        1050.00       

--- MONTH-OVER-MONTH ANOMALY DETECTION (>25% INCREASE) ---
[ALERT] Jan -> Feb: Bill jumped from Rs 356.50 to Rs 700.00 (+96.4%)
[ALERT] Mar -> Apr: Bill jumped from Rs 825.00 to Rs 2657.50 (+222.1%)
```

## 10. Conclusion
The program accurately computes tiered electricity tariffs with rebates and surcharges while automatically flagging abnormal seasonal consumption spikes
