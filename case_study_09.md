# Case Study 42: Student Marks Matrix Analysis

## 1. Problem Statement
Analyse a matrix of student marks across subjects, calculate row-wise and column-wise statistics, identify top performers, and detect subjects with low average performance.

## 2. Objectives
- Represent multi-student, multi-subject marks using a 2D nested list.
- Compute row-wise student totals, averages, and identify the overall class topper.
- Compute column-wise subject averages and flag weak subjects with average < 60.

## 3. Assumptions
- Rows correspond to 5 students; Columns correspond to 4 subjects: `['Mathematics', 'Physics', 'Programming', 'Electronics']`.
- Maximum marks per subject = 100; Low average threshold = 60.0.

## 4. Algorithm
1. Initialize `students` list, `subjects` list, and 2D `marks_matrix` nested list.
2. Iterate through rows `i` from `0` to `len(students) - 1`; sum elements across columns to get student total and average.
3. Track `highest_total` and `topper_name` during the row pass.
4. Iterate through columns `j` from `0` to `len(subjects) - 1`; sum `marks_matrix[i][j]` across all rows `i` to compute subject average.
5. Flag any subject whose average < 60.0.
6. Print formatted matrix report, topper highlight, and subject performance diagnostics.

## 5. Flowchart
```
[Start: Initialize Students, Subjects & 2D Marks Matrix]
                         |
                         v
       [Row Loop i: Compute Student Total & Average]
                         |
                         v
           [Track Maximum Total -> Topper]
                         |
                         v
    [Column Loop j: Compute Subject Average Across Rows]
                         |
                         v
        <Subject Avg < 60?> --Yes--> [Flag Low-Performing Subject]
                 | No
                 v
       [Print Matrix & Summary Report] --> [End]
```

## 6. Pseudocode
```
BEGIN
  SET students = ["Asha", "Bala", "Chitra", "Dev", "Esha"]
  SET subjects = ["Math", "Physics", "Coding", "Electronics"]
  SET matrix = [[85, 52, 90, 78], ...]
  SET max_total = -1, topper = ""
  FOR i FROM 0 TO LENGTH(students) - 1 DO
    SET row_sum = 0
    FOR j FROM 0 TO LENGTH(subjects) - 1 DO
      SET row_sum = row_sum + matrix[i][j]
    END FOR
    IF row_sum > max_total THEN SET max_total = row_sum, topper = students[i]
  END FOR
  FOR j FROM 0 TO LENGTH(subjects) - 1 DO
    SET col_sum = 0
    FOR i FROM 0 TO LENGTH(students) - 1 DO
      SET col_sum = col_sum + matrix[i][j]
    END FOR
    SET avg = col_sum / LENGTH(students)
    IF avg < 60 THEN PRINT subjects[j], "LOW AVERAGE"
  END FOR
END
```

## 7. Python Source Code
```python
# Case Study 42: Student Marks Matrix Analysis
# Syllabus topics: Nested Lists (2D Matrix), Nested Loops, Lists, Conditionals, Operators

students = ["Asha", "Bala", "Chitra", "Dev", "Esha"]
subjects = ["Math", "Physics", "Coding", "Electronics"]

# 5x4 Nested List Matrix
marks_matrix = [
    [88, 54, 92, 76],  # Asha
    [72, 48, 81, 65],  # Bala
    [95, 62, 96, 89],  # Chitra
    [60, 45, 70, 58],  # Dev
    [84, 56, 88, 74]   # Esha
]

num_students = len(students)
num_subjects = len(subjects)

print("=" * 76)
print("STUDENT MARKS MATRIX & SUBJECT PERFORMANCE ANALYSIS")
print("=" * 76)

header = f"{'Student':<12}"
for sub in subjects:
    header += f"{sub:<13}"
header += f"{'Total':<9}{'Average'}"
print(header)
print("-" * 76)

topper_name = ""
highest_total = -1

# Row-wise computation
for i in range(num_students):
    row_total = 0
    row_str = f"{students[i]:<12}"
    for j in range(num_subjects):
        score = marks_matrix[i][j]
        row_total += score
        row_str += f"{score:<13}"
    row_avg = row_total / num_subjects
    row_str += f"{row_total:<9}{row_avg:.2f}"
    print(row_str)

    if row_total > highest_total:
        highest_total = row_total
        topper_name = students[i]

print("-" * 76)

# Column-wise computation
avg_row = f"{'Subj Avg':<12}"
weak_subjects = []

for j in range(num_subjects):
    col_total = 0
    for i in range(num_students):
        col_total += marks_matrix[i][j]
    col_avg = col_total / num_students
    avg_row += f"{col_avg:<13.2f}"
    if col_avg < 60.0:
        weak_subjects.append((subjects[j], col_avg))

print(avg_row)
print("=" * 76)
print(f"Top Performer         : {topper_name} (Total: {highest_total}/{num_subjects * 100})")
if len(weak_subjects) > 0:
    for sub_name, sub_avg in weak_subjects:
        print(f"Low Average Alert     : {sub_name} (Class Average: {sub_avg:.2f} < 60.0)")
else:
    print("Low Average Alert     : None (All subjects >= 60.0)")
print("=" * 76)
```

## 8. Test Cases
| Test Case | Matrix Dimension | Expected Topper | Expected Weak Subject |
| :--- | :--- | :--- | :--- |
| TC-01 (Row Stats) | Chitra row `[95, 62, 96, 89]` | Chitra (Total: 342, Avg: 85.50) | - |
| TC-02 (Col Stats) | Physics col `[54, 48, 62, 45, 56]` | - | Physics (Avg: 53.00 < 60.0) |

## 9. Output
```
============================================================================
STUDENT MARKS MATRIX & SUBJECT PERFORMANCE ANALYSIS
============================================================================
Student     Math         Physics      Coding       Electronics  Total    Average
----------------------------------------------------------------------------
Asha        88           54           92           76           310      77.50
Bala        72           48           81           65           266      66.50
Chitra      95           62           96           89           342      85.50
Dev         60           45           70           58           233      58.25
Esha        84           56           88           74           302      75.50
----------------------------------------------------------------------------
Subj Avg    79.80        53.00        85.40        72.40        
============================================================================
Top Performer         : Chitra (Total: 342/400)
Low Average Alert     : Physics (Class Average: 53.00 < 60.0)
============================================================================
```

## 10. Conclusion
Nested list traversal enables clean row-wise student aggregation and column-wise subject be
