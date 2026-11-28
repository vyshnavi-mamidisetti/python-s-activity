
## 1. Problem Statement
Calculate gross salary from basic pay, allowances, overtime, and incentives; apply progressive deductions and generate a formatted salary statement.

## 2. Objectives
- Compute gross earnings combining basic salary, HRA, DA, overtime wages, and performance incentives.
- Apply progressive income tax slabs alongside Provident Fund (PF) and Professional Tax.
- Generate a structured, aligned payroll statement for all employees.

## 3. Assumptions
- Employee tuple format: (emp_id, name, basic_pay, overtime_hours, performance_rating).
- HRA = 20% of Basic; DA = 15% of Basic; Overtime rate = Rs 250/hour.
- Incentive: Rating 'A' -> Rs 5000, 'B' -> Rs 2500, 'C' -> Rs 0.
- Deductions: PF = 12% of Basic; Professional Tax = Rs 200; Progressive Income Tax on Gross: 0% up to 30,000; 10% on 30,001–60,000; 20% above 60,000.

## 4. Algorithm
1. Store employee records as a list of tuples.
2. Loop through each employee tuple and unpack `emp_id, name, basic, ot_hours, rating`.
3. Compute `hra = 0.20 * basic`, `da = 0.15 * basic`, and `ot_pay = ot_hours * 250`.
4. Assign `incentive` using conditional checks on `rating`.
5. Sum all earnings to find `gross_salary`.
6. Calculate `pf = 0.12 * basic`, `prof_tax = 200.0`, and progressive `income_tax` on `gross_salary`.
7. Compute `net_salary = gross_salary - (pf + prof_tax + income_tax)`.
8. Print formatted payslip summary rows and company payroll totals.

## 5. Flowchart
```
[Start]
   |
   v
[Load Employee Tuples]
   |
   v
[Loop: Next Employee] --Done--> [Print Total Payroll Summary] --> [End]
   |
   v
[Compute HRA, DA, Overtime, Incentive]
   |
   v
[Gross = Basic + HRA + DA + OT + Incentive]
   |
   v
[Compute PF, Prof. Tax & Progressive Income Tax]
   |
   v
[Net = Gross - Total Deductions]
   |
   v
[Display Formatted Row & Accumulate Totals]
```

## 6. Pseudocode
```
BEGIN
  SET employees = [("E01", "Ananya", 45000, 10, "A"), ...]
  FOR EACH emp IN employees DO
    UNPACK eid, name, basic, ot_hrs, rating FROM emp
    SET hra = 0.20 * basic
    SET da = 0.15 * basic
    SET ot = ot_hrs * 250
    SET inc = 5000 IF rating == "A" ELSE (2500 IF rating == "B" ELSE 0)
    SET gross = basic + hra + da + ot + inc
    SET pf = 0.12 * basic
    SET pt = 200
    CALCULATE progressive tax on gross
    SET net = gross - (pf + pt + tax)
    PRINT eid, name, gross, deductions, net
  END FOR
END
```

## 7. Python Source Code
```python
# Case Study 4: Employee Payroll and Deduction Analysis
# Syllabus topics: Variables, Data Types, Operators, Conditionals, Loops, Tuples, Unpacking, Strings

employees = [
    ("EMP01", "Ananya Verma", 50000.0, 8, "A"),
    ("EMP02", "Suresh Kumar", 28000.0, 4, "B"),
    ("EMP03", "Priya Menon", 75000.0, 0, "A"),
    ("EMP04", "Rahul Nair", 20000.0, 12, "C")
]

total_gross_payout = 0.0
total_net_payout = 0.0
total_tax_collected = 0.0

print("=" * 88)
print("MONTHLY EMPLOYEE PAYROLL & DEDUCTION STATEMENT")
print("=" * 88)
print(f"{'ID':<7}{'Name':<16}{'Basic':<10}{'Allow+OT':<11}{'Gross':<11}{'PF+PT':<10}{'Tax':<10}{'Net Pay':<11}")
print("-" * 88)

for emp in employees:
    eid, name, basic, ot_hours, rating = emp

    # Earnings
    hra = 0.20 * basic
    da = 0.15 * basic
    overtime_pay = ot_hours * 250.0

    if rating == "A":
        incentive = 5000.0
    elif rating == "B":
        incentive = 2500.0
    else:
        incentive = 0.0

    allow_and_ot = hra + da + overtime_pay + incentive
    gross_salary = basic + allow_and_ot

    # Deductions
    pf = 0.12 * basic
    prof_tax = 200.0

    if gross_salary <= 30000.0:
        income_tax = 0.0
    elif gross_salary <= 60000.0:
        income_tax = (gross_salary - 30000.0) * 0.10
    else:
        income_tax = (30000.0 * 0.10) + (gross_salary - 60000.0) * 0.20

    total_deductions = pf + prof_tax + income_tax
    net_salary = gross_salary - total_deductions

    total_gross_payout += gross_salary
    total_net_payout += net_salary
    total_tax_collected += income_tax

    print(f"{eid:<7}{name:<16}{basic:<10.2f}{allow_and_ot:<11.2f}{gross_salary:<11.2f}"
          f"{(pf + prof_tax):<10.2f}{income_tax:<10.2f}{net_salary:<11.2f}")

print("-" * 88)
print(f"Total Gross Payroll : Rs {total_gross_payout:,.2f}")
print(f"Total Income Tax    : Rs {total_tax_collected:,.2f}")
print(f"Total Net Disbursed : Rs {total_net_payout:,.2f}")
print("=" * 88)
```

## 8. Test Cases
| Test Case | Employee Input | Expected Gross | Expected Tax | Expected Net |
| :--- | :--- | :--- | :--- | :--- |
| TC-01 (High bracket) | EMP03: Basic 75k, 0 OT, Rating A | 75000 + 26250 + 5000 = 106250 | 3000 + 46250*0.2 = 12250 | 106250 - (9000+200+12250) = 84800 |
| TC-02 (Zero tax bracket) | EMP04: Basic 20k, 12 OT, Rating C | 20000 + 7000 + 3000 = 30000 | 0.00 | 30000 - (2400+200) = 27400 |

## 9. Output
```
========================================================================================
MONTHLY EMPLOYEE PAYROLL & DEDUCTION STATEMENT
========================================================================================
ID     Name            Basic     Allow+OT   Gross      PF+PT     Tax       Net Pay    
----------------------------------------------------------------------------------------
EMP01  Ananya Verma    50000.00  24500.00   74500.00   6200.00   5900.00   62400.00   
EMP02  Suresh Kumar    28000.00  13300.00   41300.00   3560.00   1130.00   36610.00   
EMP03  Priya Menon     75000.00  31250.00   106250.00  9200.00   12250.00  84800.00   
EMP04  Rahul Nair      20000.00  10000.00   30000.00   2600.00   0.00      27400.00   
----------------------------------------------------------------------------------------
Total Gross Payroll : Rs 252,050.00
Total Income Tax    : Rs 19,280.00
Total Net Disbursed : Rs 211,210.00
========================================================================================
```

## 10. Conclusion
The payroll module automates complex allowance calculations, progressive income tax tiers, and statutory deductions cleanly using tuple unpacking and conditional blocks.
