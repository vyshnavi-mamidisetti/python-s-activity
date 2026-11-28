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
