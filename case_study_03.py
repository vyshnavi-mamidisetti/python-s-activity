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
