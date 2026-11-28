# Case Study 13: ATM Transaction Sequence Simulation
# Syllabus topics: Variables, Operators, Conditionals, Loops, Lists, Tuples, Strings

balance = 15000
MIN_BALANCE = 1000
MAX_WITHDRAWAL = 10000

transactions = [
    ("TXN01", "DEPOSIT", 5000),
    ("TXN02", "WITHDRAW", 12000),   # Reject: exceeds single withdrawal limit
    ("TXN03", "WITHDRAW", 8550),    # Reject: not a multiple of 100
    ("TXN04", "WITHDRAW", 8500),    # Approve: balance becomes 11500
    ("TXN05", "WITHDRAW", 10800),   # Reject: exceeds limit
    ("TXN06", "WITHDRAW", 10000),   # Approve: balance becomes 1500
    ("TXN07", "WITHDRAW", 800),     # Reject: breaches Rs 1000 minimum balance
    ("TXN08", "DEPOSIT", -500)      # Reject: negative amount
]

approved_count = 0
rejected_count = 0
total_deposited = 0
total_withdrawn = 0

print("=" * 78)
print(f"ATM TRANSACTION SIMULATION | OPENING BALANCE: Rs {balance}")
print("=" * 78)
print(f"{'Txn ID':<8}{'Type':<11}{'Amount':<10}{'Status':<11}{'Balance':<11}{'Remarks'}")
print("-" * 78)

for txn in transactions:
    tid, ttype, amount = txn

    if amount <= 0 or amount % 100 != 0:
        rejected_count += 1
        print(f"{tid:<8}{ttype:<11}{amount:<10}{'REJECTED':<11}{balance:<11}Must be positive multiple of 100")
    elif ttype == "DEPOSIT":
        balance += amount
        total_deposited += amount
        approved_count += 1
        print(f"{tid:<8}{ttype:<11}{amount:<10}{'APPROVED':<11}{balance:<11}Cash deposited")
    elif ttype == "WITHDRAW":
        if amount > MAX_WITHDRAWAL:
            rejected_count += 1
            print(f"{tid:<8}{ttype:<11}{amount:<10}{'REJECTED':<11}{balance:<11}Exceeds max limit (Rs {MAX_WITHDRAWAL})")
        elif (balance - amount) < MIN_BALANCE:
            rejected_count += 1
            print(f"{tid:<8}{ttype:<11}{amount:<10}{'REJECTED':<11}{balance:<11}Below min balance (Rs {MIN_BALANCE})")
        else:
            balance -= amount
            total_withdrawn += amount
            approved_count += 1
            print(f"{tid:<8}{ttype:<11}{amount:<10}{'APPROVED':<11}{balance:<11}Cash dispensed")
    else:
        rejected_count += 1
        print(f"{tid:<8}{ttype:<11}{amount:<10}{'REJECTED':<11}{balance:<11}Unknown operation")

print("=" * 78)
print(f"Approved Txns: {approved_count} | Rejected Txns: {rejected_count}")
print(f"Total Deposited: Rs {total_deposited} | Total Withdrawn: Rs {total_withdrawn}")
print(f"CLOSING BALANCE: Rs {balance}")
print("=" * 78)
