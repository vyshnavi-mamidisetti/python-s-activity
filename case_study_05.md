# Case Study 13: ATM Transaction Sequence Simulation

## 1. Problem Statement
Process a sequence of deposits and withdrawals, maintain a simulated balance, enforce withdrawal limits, reject invalid transactions, and produce a transaction summary.

## 2. Objectives
- Maintain a running account balance across sequential ATM operations.
- Enforce per-transaction withdrawal caps, minimum balance requirements, and valid denomination multiples (Rs 100).
- Log approved vs. rejected transactions with clear failure reasons.

## 3. Assumptions
- Initial balance = Rs 15,000; Minimum balance required = Rs 1,000; Max single withdrawal = Rs 10,000.
- All deposit and withdrawal amounts must be positive multiples of Rs 100.
- Transactions are represented as tuples: (txn_id, txn_type, amount).

## 4. Algorithm
1. Initialize `balance = 15000`, `total_deposited = 0`, `total_withdrawn = 0`, and counters for approved/rejected transactions.
2. Loop through each transaction tuple `(tid, ttype, amount)`.
3. Validate `amount > 0` and `amount % 100 == 0`.
4. If `ttype == 'DEPOSIT'`, add `amount` to `balance` and increment `total_deposited`.
5. If `ttype == 'WITHDRAW'`, check `amount <= 10000` and `balance - amount >= 1000`. If valid, deduct `amount`; otherwise reject with reason.
6. Print real-time status for each transaction and a final session summary.

## 5. Flowchart
```
[Start: Balance = 15000]
          |
          v
[Loop: Next Transaction] --Done--> [Print Final ATM Summary] --> [End]
          |
          v
<Amount > 0 & Multiple of 100?> --No--> [Reject: Invalid Amount]
          | Yes
          v
   <Type == DEPOSIT?> --Yes--> [Balance += Amount; Log Approved]
          | No (WITHDRAW)
          v
<Amount <= 10000 & Balance - Amount >= 1000?> --No--> [Reject: Limit/Funds]
          | Yes
          v
[Balance -= Amount; Log Approved]
```

## 6. Pseudocode
```
BEGIN
  SET balance = 15000
  SET txns = [("T01", "DEPOSIT", 5000), ("T02", "WITHDRAW", 12000), ...]
  FOR EACH (tid, ttype, amt) IN txns DO
    IF amt <= 0 OR amt % 100 != 0 THEN
      PRINT tid, "REJECTED: Invalid denomination"
    ELSE IF ttype == "DEPOSIT" THEN
      SET balance = balance + amt
      PRINT tid, "APPROVED"
    ELSE IF ttype == "WITHDRAW" THEN
      IF amt > 10000 THEN PRINT tid, "REJECTED: Exceeds Rs 10,000 limit"
      ELSE IF balance - amt < 1000 THEN PRINT tid, "REJECTED: Insufficient balance"
      ELSE
        SET balance = balance - amt
        PRINT tid, "APPROVED"
      END IF
    END IF
  END FOR
  PRINT summary
END
```

## 7. Python Source Code
```python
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
```

## 8. Test Cases
| Test Case | Transaction Input | Expected Status & Balance |
| :--- | :--- | :--- |
| TC-01 (Valid Deposit) | TXN01: DEPOSIT 5000 | APPROVED, Balance = Rs 20,000 |
| TC-02 (Max Limit Breach) | TXN02: WITHDRAW 12000 | REJECTED (Exceeds Rs 10,000), Balance = Rs 20,000 |
| TC-03 (Invalid Denomination) | TXN03: WITHDRAW 8550 | REJECTED (Not multiple of 100) |
| TC-04 (Min Balance Breach) | TXN07: WITHDRAW 800 when Bal=1500 | REJECTED (1500-800 = 700 < 1000 min) |

## 9. Output
```
==============================================================================
ATM TRANSACTION SIMULATION | OPENING BALANCE: Rs 15000
==============================================================================
Txn ID  Type       Amount    Status     Balance    Remarks
------------------------------------------------------------------------------
TXN01   DEPOSIT    5000      APPROVED   20000      Cash deposited
TXN02   WITHDRAW   12000     REJECTED   20000      Exceeds max limit (Rs 10000)
TXN03   WITHDRAW   8550      REJECTED   20000      Must be positive multiple of 100
TXN04   WITHDRAW   8500      APPROVED   11500      Cash dispensed
TXN05   WITHDRAW   10800     REJECTED   11500      Exceeds max limit (Rs 10000)
TXN06   WITHDRAW   10000     APPROVED   1500       Cash dispensed
TXN07   WITHDRAW   800       REJECTED   1500       Below min balance (Rs 1000)
TXN08   DEPOSIT    -500      REJECTED   1500       Must be positive multiple of 100
==============================================================================
Approved Txns: 3 | Rejected Txns: 5
Total Deposited: Rs 5000 | Total Withdrawn: Rs 18500
CLOSING BALANCE: Rs 1500
==============================================================================
```

## 10. Conclusion
The ATM state machine enforces banking invariants reliably, preventing overdrafts, invalid 
