# Case Study 1: University Scholarship Allocation

## 1. Problem Statement
Design a system that evaluates applicants using aggregate marks, subject-wise minimum scores, attendance, and income criteria, ranks eligible students, and resolves ties using predefined rules.

## 2. Objectives
- Validate student eligibility based on subject-wise minimum marks, overall aggregate percentage, minimum attendance, and maximum annual family income.
- Rank eligible applicants in descending order of aggregate marks.
- Resolve ties deterministically using higher mathematics marks first, followed by higher attendance percentage.

## 3. Assumptions
- Each student record is stored as a tuple: (student_id, name, [math, physics, chemistry], attendance_pct, family_income).
- Eligibility criteria: minimum 50 in every subject, aggregate >= 75.0%, attendance >= 80.0%, and family income <= 300000.
- Maximum marks per subject is 100.

## 4. Algorithm
1. Start the program and initialize the list of applicant tuples.
2. Create an empty list `eligible_students` and `rejected_students`.
3. Loop through each applicant tuple and unpack `sid, name, marks, attendance, income`.
4. Check if all subjects in `marks` are >= 50 using a loop.
5. Calculate aggregate percentage = (sum of marks / 300) * 100.
6. If subject minimum, aggregate >= 75, attendance >= 80, and income <= 300000 hold true, append `(aggregate, marks[0], attendance, sid, name, income)` to `eligible_students`; else add to `rejected_students`.
7. Sort `eligible_students` in descending order using nested loops (bubble/selection sort) comparing aggregate, then math marks, then attendance.
8. Display the ranked scholarship list and rejected applicants with reasons.
9. Stop.

## 5. Flowchart
```
[Start]
   |
   v
[Load Applicant Tuples]
   |
   v
[Loop: Next Applicant?] --No--> [Sort Eligible List (Aggregate, Math, Attendance)]
   | Yes                                    |
   v                                        v
[Unpack Tuple & Compute Aggregate]   [Print Ranked Merit List]
   |                                        |
   v                                        v
<Meets All Criteria?>                      [End]
  | Yes          | No
  v              v
[Add to        [Add to
 Eligible]      Rejected]
  |              |
  +------+-------+
         |
         v
   (Next Iteration)
```

## 6. Pseudocode
```
BEGIN
  SET applicants = [(101, "Aarav", [92, 88, 85], 90.0, 220000), ...]
  SET eligible = []
  FOR EACH record IN applicants DO
    UNPACK sid, name, marks, att, inc FROM record
    SET sub_ok = TRUE
    SET total = 0
    FOR EACH m IN marks DO
      IF m < 50 THEN SET sub_ok = FALSE
      SET total = total + m
    END FOR
    SET agg = (total / 300.0) * 100
    IF sub_ok AND agg >= 75.0 AND att >= 80.0 AND inc <= 300000 THEN
      APPEND (agg, marks[0], att, sid, name, inc) TO eligible
    END IF
  END FOR
  SORT eligible DESCENDING BY (agg, math_mark, att)
  PRINT ranked eligible list
END
```

## 7. Python Source Code
```python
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
```

## 8. Test Cases
| Test Case | Input Summary | Expected Output |
| :--- | :--- | :--- |
| TC-01 (Tie-breaker 1) | S101 & S102 both have 88.33% aggregate; S102 has Math=95 vs S101 Math=92 | S102 ranks ahead of S101 |
| TC-02 (Tie-breaker 2) | S103 & S102 both have 88.33% aggregate & Math=95; S103 Attendance=94% vs 88% | S103 ranks #1 ahead of S102 |
| TC-03 (Subject Fail) | S104 has Math=48 (<50) despite 78.33% aggregate | Rejected: Subject score < 50 |
| TC-04 (Income Fail) | S105 has income 3,50,000 (>3,00,000) | Rejected: Income > 3,00,000 |

## 9. Output
```
========================================================================
UNIVERSITY SCHOLARSHIP ALLOCATION SYSTEM
========================================================================

--- RANKED ELIGIBLE CANDIDATES ---
Rank  ID      Name            Agg(%)    Math    Att(%)    Income    
------------------------------------------------------------------------
1     S103    Rohan Das       88.33     95      94.0      250000    
2     S102    Diya Verma      88.33     95      88.0      180000    
3     S101    Aarav Sharma    88.33     92      91.0      210000    
4     S107    Karthik Iyer    76.00     76      82.0      280000    

--- REJECTED CANDIDATES ---
S104 (Sneha Nair): Rejected -> Subject score < 50
S105 (Vikram Rao): Rejected -> Income > 3,00,000
S106 (Meera Joshi): Rejected -> Attendance < 80%
```

## 10. Conclusion
The scholarship allocation system accurately filters ineligible candidates, reports specific disqualification criteria, and ranks qualified students using deterministic multi-level tuple comparisons.
Python Code: 


case_studies_output/01_university_scholarship_allocation
 PY 
Case Study 2: Progressive Electricity Billing

Markdown Documentation: 


case_studies_output/02_progressive_electricity_billing
 MD 
Python Code: 


case_studies_output/02_progressive_electricity_billing
 PY 
Case Study 4: Employee Payroll and Deduction Analysis

Markdown Documentation: 


case_studies_output/04_employee_payroll_deduction_analysis
 MD 
Python Code: 


case_studies_output/04_employee_payroll_deduction_analysis
 PY 
Case Study 7: Retail Billing with Multiple Discount Rules

Markdown Documentation: 


case_studies_output/07_retail_billing_multiple_discounts
 MD 
Python Code: 


case_studies_output/07_retail_billing_multiple_discounts
 PY 
Case Study 13: ATM Transaction Sequence Simulation

Markdown Documentation: 


case_studies_output/13_atm_transaction_sequence_simulation
 MD 
Python Code: 


case_studies_output/13_atm_transaction_sequence_simulation
 PY 
Case Study 27: Advanced Numeric Pattern Generator

Markdown Documentation: 


case_studies_output/27_advanced_numeric_pattern_generator
 MD 
Python Code: 


case_studies_output/27_advanced_numeric_pattern_generator
 PY 
Case Study 29: Password Policy Validation Engine

Markdown Documentation: 


case_studies_output/29_password_policy_validation_engine
 MD 
Python Code: 


case_studies_output/29_password_policy_validation_engine
 PY 
Case Study 31: String-Based Examination Answer Evaluation

Markdown Documentation: 


case_studies_output/31_string_based_exam_answer_evaluation
 MD 
Python Code: 


case_studies_output/31_string_based_exam_answer_evaluation
 PY 
Case Study 42: Student Marks Matrix Analysis

Markdown Documentation: 


case_studies_output/42_student_marks_matrix_analysis
 MD 
Python Code: 


case_studies_output/42_student_marks_matrix_analysis
 PY 
Case Study 48: Tuple-Based Employee Shift Conflict Detection

Markdown Documentation: 


case_studies_output/48_tuple_employee_shift_conflict_detection
 MD 
Python Code: 


case_studies_output/48_tuple_employee_shift_conflict_detection
 PY 
Case Study 51: Bus Passenger Occupancy Simulation (Bonus 11th case study included in archive)

Markdown Documentation: 


case_studies_output/51_bus_passenger_occupancy_simulation
 MD 
Python Code: 


case_studies_output/51_bus_passenger_occupancy_simulation
# Case Study 51: Bus Passenger Occupancy Simulation
# Syllabus topics: Tuples, Unpacking, Loops, Conditionals, Variables, Arithmetic Operators

MAX_CAPACITY = 50
onboard = 0
peak_passengers = 0
peak_stop = ""
violations = []

route_stops = [
    (1, "Central Terminal", 0, 24),
    (2, "Tech Park Gate", 5, 19),
    (3, "City Mall", 8, 25),       # 38 - 8 + 25 = 55 -> Violation (+5)
    (4, "University North", 20, 12), # 55 - 20 + 12 = 47 -> Normal
    (5, "Engineering Block", 10, 16),# 47 - 10 + 16 = 53 -> Violation (+3)
    (6, "Hostel Complex", 53, 0)     # 53 - 53 + 0 = 0 -> Empty at terminus
]

print("=" * 82)
print(f"CAMPUS BUS OCCUPANCY SIMULATION | MAX CAPACITY: {MAX_CAPACITY} PASSENGERS")
print("=" * 82)
print(f"{'Stop':<6}{'Stop Name':<20}{'Alighted':<10}{'Boarded':<10}{'Onboard':<10}{'Status'}")
print("-" * 82)

for stop in route_stops:
    stop_no, stop_name, alighted, boarded = stop

    if alighted > onboard:
        alighted = onboard

    onboard = onboard - alighted + boarded

    if onboard > peak_passengers:
        peak_passengers = onboard
        peak_stop = stop_name

    if onboard > MAX_CAPACITY:
        excess = onboard - MAX_CAPACITY
        status = f"VIOLATION (+{excess} over limit)"
        violations.append((stop_no, stop_name, onboard, excess))
    else:
        status = "OK"

    print(f"{stop_no:<6}{stop_name:<20}{alighted:<10}{boarded:<10}{onboard:<10}{status}")

print("=" * 82)
print(f"Peak Occupancy : {peak_passengers} passengers at '{peak_stop}'")
print(f"Total Overloaded Stops: {len(violations)}")
for v_no, v_name, v_load, v_exc in violations:
    print(f"  * Stop {v_no} ({v_name}): {v_load} onboard ({v_exc} above capacity)")
print("=" * 82)
Each .md file contains all required sections (Problem Statement, Objectives, Assumptions, Algorithm, ASCII Flowchart, Pseudocode, Python Source Code, Test Cases, Verified Console Output, and Conclusion) ready to push directly to your Python-Activity-Based-Learning GitHub repository.   
Python Activity1 case studies.pdf
