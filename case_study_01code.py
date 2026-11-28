# Case Study 1: University Scholarship Allocation
# Syllabus topics: Tuples, Tuple Unpacking, Lists, Nested Lists, Loops, Conditionals, Operators

applicants = [
    ("S101", "Aarav Sharma", [92, 85, 88], 91.0, 210000),
    ("S102", "Diya Verma", [95, 85, 85], 88.0, 180000),   # Same aggregate as S101 (88.33%), higher Math
    ("S103", "Rohan Das", [95, 85, 85], 94.0, 250000),    # Same aggregate & Math as S102, higher Attendance
    ("S104", "Sneha Nair", [48, 95, 92], 96.0, 150000),   # Fails subject minimum (<50 in Math)
    ("S105", "Vikram Rao", [80, 78, 82], 85.0, 350000),   # Fails income limit (>300000)
    ("S106", "Meera Joshi", [82, 80, 78], 76.0, 190000),  # Fails attendance (<80%)
    ("S107", "Karthik Iyer", [76, 75, 77], 82.0, 280000)  # Eligible
]

eligible = []
rejected = []

print("=" * 72)
print("UNIVERSITY SCHOLARSHIP ALLOCATION SYSTEM")
print("=" * 72)

for student in applicants:
    sid, name, marks, attendance, income = student
    total_marks = 0
    subject_pass = True
    for m in marks:
        if m < 50:
            subject_pass = False
        total_marks += m

    aggregate = (total_marks / 300.0) * 100.0

    reasons = []
    if not subject_pass:
        reasons.append("Subject score < 50")
    if aggregate < 75.0:
        reasons.append("Aggregate < 75%")
    if attendance < 80.0:
        reasons.append("Attendance < 80%")
    if income > 300000:
        reasons.append("Income > 3,00,000")

    if len(reasons) == 0:
        # Store tie-breaking keys first in tuple: (aggregate, math_marks, attendance, sid, name, income)
        eligible.append((round(aggregate, 2), marks[0], attendance, sid, name, income))
    else:
        rejected.append((sid, name, reasons))

# Manual Bubble Sort in descending order using tuple comparison (Aggregate -> Math -> Attendance)
n = len(eligible)
for i in range(n):
    for j in range(0, n - i - 1):
        if eligible[j] < eligible[j + 1]:
            temp = eligible[j]
            eligible[j] = eligible[j + 1]
            eligible[j + 1] = temp

print("\n--- RANKED ELIGIBLE CANDIDATES ---")
print(f"{'Rank':<6}{'ID':<8}{'Name':<16}{'Agg(%)':<10}{'Math':<8}{'Att(%)':<10}{'Income':<10}")
print("-" * 72)
rank = 1
for item in eligible:
    agg, math_m, att, sid, name, inc = item
    print(f"{rank:<6}{sid:<8}{name:<16}{agg:<10.2f}{math_m:<8}{att:<10.1f}{inc:<10}")
    rank += 1

print("\n--- REJECTED CANDIDATES ---")
for rec in rejected:
    sid, name, r_list = rec
    reason_str = ", ".join(r_list)
    print(f"{sid} ({name}): Rejected -> {reason_str}")
