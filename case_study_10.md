


MD icon
case_studies_output/48_tuple_employee_shift_conflict_detection
# Case Study 48: Tuple-Based Employee Shift Conflict Detection

## 1. Problem Statement
Represent employee shifts as tuples, compare time intervals, detect overlapping assignments, and identify employees with conflicting schedules.

## 2. Objectives
- Store shift assignments as immutable tuples `(emp_id, emp_name, day, start_hour, end_hour)`.
- Compare pairs of shifts on the same day for the same employee using interval intersection logic.
- Report all overlapping shift pairs and list employees with scheduling conflicts.

## 3. Assumptions
- Shift hours are represented in 24-hour integer format (e.g., 9 to 17).
- Two intervals `[start1, end1)` and `[start2, end2)` overlap if and only if `start1 < end2` and `start2 < end1` (back-to-back shifts like 9–13 and 13–17 do NOT conflict).

## 4. Algorithm
1. Initialize list of shift tuples `shifts`.
2. Use nested loops `i` from `0` to `n - 1` and `j` from `i + 1` to `n - 1` to compare every unique pair of shifts.
3. Unpack both shift tuples.
4. Check if `emp_id1 == emp_id2` and `day1 == day2`.
5. If same employee and day, check interval overlap: `start1 < end2 and start2 < end1`.
6. Record conflict details and add employee to `conflicted_employees` list (avoiding duplicates).
7. Display all detected conflicts and summary of affected staff.

## 5. Flowchart
```
[Start: Load Shift Tuples]
            |
            v
[Outer Loop i = 0..N-1] --Done--> [Print Conflict Summary] --> [End]
            |
            v
[Inner Loop j = i+1..N-1]
            |
            v
<Same Emp ID & Same Day?> --No--> (Next j)
            | Yes
            v
<start1 < end2 AND start2 < end1?> --No--> (Next j)
            | Yes
            v
[Log Overlapping Shift Pair & Employee]
```

## 6. Pseudocode
```
BEGIN
  SET shifts = [("E101", "Vikram", "Mon", 9, 14), ("E101", "Vikram", "Mon", 13, 18), ...]
  SET conflicts = []
  FOR i FROM 0 TO LENGTH(shifts) - 1 DO
    FOR j FROM i + 1 TO LENGTH(shifts) - 1 DO
      UNPACK id1, name1, d1, s1, e1 FROM shifts[i]
      UNPACK id2, name2, d2, s2, e2 FROM shifts[j]
      IF id1 == id2 AND d1 == d2 THEN
        IF s1 < e2 AND s2 < e1 THEN
          APPEND (id1, name1, d1, s1, e1, s2, e2) TO conflicts
        END IF
      END IF
    END FOR
  END FOR
  PRINT conflicts
END
```

## 7. Python Source Code
```python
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
```

## 8. Test Cases
| Test Case | Shift Pair Compared | Expected Outcome |
| :--- | :--- | :--- |
| TC-01 (Partial Overlap) | E101 Monday (09–14) vs (13–18) | Conflict detected (13:00–14:00) |
| TC-02 (Adjacent Shifts) | E102 Monday (09–13) vs (13–17) | No conflict (`13 < 13` is False) |
| TC-03 (Enclosed Overlap) | E103 Tuesday (10–16) vs (11–15) | Conflict detected (11:00–15:00) |

## 9. Output
```
==============================================================================
EMPLOYEE SHIFT SCHEDULE CONFLICT AUDIT
==============================================================================
Total Shift Assignments Checked: 7

DETECTED CONFLICTS (2):
------------------------------------------------------------------------------
[CONFLICT] E101 - Vikram Das on Monday: Shift (09:00-14:00) overlaps with (13:00-18:00) [Overlap: 13:00-14:00]
[CONFLICT] E103 - Rohan Joshi on Tuesday: Shift (10:00-16:00) overlaps with (11:00-15:00) [Overlap: 11:00-15:00]

Employees Requiring Schedule Revision:
  * E101 (Vikram Das)
  * E103 (Rohan Joshi)
==============================================================================
```

## 10. Conclusion
Pairwise tuple unpacking and interval boundary comparisons accurately distinguish valid back-to-back shifts from true overlapping schedule conflicts.
