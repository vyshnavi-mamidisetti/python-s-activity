


PY icon
case_studies_output/48_tuple_employee_shift_conflict_detection
# Case Study 48: Tuple-Based Employee Shift Conflict Detection
# Syllabus topics: Tuples, Tuple Unpacking, Nested Loops, Conditionals, Lists

shifts = [
    ("E101", "Vikram Das", "Monday", 9, 14),
    ("E101", "Vikram Das", "Monday", 13, 18),     # Overlaps (13:00 - 14:00)
    ("E102", "Meera Nair", "Monday", 9, 13),
    ("E102", "Meera Nair", "Monday", 13, 17),     # Back-to-back, NO overlap
    ("E103", "Rohan Joshi", "Tuesday", 10, 16),
    ("E103", "Rohan Joshi", "Tuesday", 11, 15),   # Completely inside earlier shift
    ("E101", "Vikram Das", "Wednesday", 9, 17)
]

conflicts = []
conflicted_employees = []

n = len(shifts)
for i in range(n):
    id1, name1, day1, s1, e1 = shifts[i]
    for j in range(i + 1, n):
        id2, name2, day2, s2, e2 = shifts[j]

        if id1 == id2 and day1 == day2:
            if s1 < e2 and s2 < e1:
                conflicts.append((id1, name1, day1, s1, e1, s2, e2))
                emp_label = f"{id1} ({name1})"
                if emp_label not in conflicted_employees:
                    conflicted_employees.append(emp_label)

print("=" * 78)
print("EMPLOYEE SHIFT SCHEDULE CONFLICT AUDIT")
print("=" * 78)
print(f"Total Shift Assignments Checked: {n}
")

if len(conflicts) == 0:
    print("No scheduling conflicts detected.")
else:
    print(f"DETECTED CONFLICTS ({len(conflicts)}):")
    print("-" * 78)
    for c in conflicts:
        eid, ename, day, s1, e1, s2, e2 = c
        overlap_start = s1 if s1 > s2 else s2
        overlap_end = e1 if e1 < e2 else e2
        print(f"[CONFLICT] {eid} - {ename} on {day}: "
              f"Shift ({s1:02d}:00-{e1:02d}:00) overlaps with ({s2:02d}:00-{e2:02d}:00) "
              f"[Overlap: {overlap_start:02d}:00-{overlap_end:02d}:00]")

    print("
Employees Requiring Schedule Revision:")
    for emp in conflicted_employees:
        print(f"  * {emp}")
print("=" * 78)
