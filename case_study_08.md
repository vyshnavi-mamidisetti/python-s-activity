# Case Study 31: String-Based Examination Answer Evaluation

## 1. Problem Statement
Compare answer strings against an answer key, calculate correct, incorrect, and unanswered responses, apply negative marking, and produce student-wise results.

## 2. Objectives
- Compare student OMR response strings position-by-position against a master answer key.
- Classify responses into Correct (+4 marks), Incorrect (-1 negative mark), and Unanswered (`-` -> 0 marks).
- Generate student-wise scorecards, percentages, and pass/fail status.

## 3. Assumptions
- Answer key has 10 questions: `'ABCDABCDAB'`.
- Scoring scheme: +4 for exact match, -1 for wrong option, 0 for `'-'` (unanswered).
- Pass threshold: >= 50% of maximum marks (i.e., >= 20 out of 40).

## 4. Algorithm
1. Store master `answer_key` string and list of student response tuples `(roll_no, name, response_str)`.
2. Validate that `len(response_str) == len(answer_key)`.
3. Loop over character indices `0` to `len(answer_key) - 1`.
4. If `response_str[i] == '-'`, increment `unanswered`; elif `response_str[i] == answer_key[i]`, increment `correct`; else increment `incorrect`.
5. Compute `net_score = (correct * 4) - (incorrect * 1)` and percentage.
6. Determine `PASS` if `net_score >= 20` else `FAIL`, and print formatted scorecard.

## 5. Flowchart
```
[Start: Load Answer Key & Student Tuples]
                   |
                   v
       [Loop: Next Student] --Done--> [Print Class Summary] --> [End]
                   |
                   v
     [Loop Index i = 0 to N-1]
        /        |        \
  (resp=='-') (resp==key) (else)
      /          |          \
 [Unans+1]   [Corr+1]    [Incorr+1]
      \          |          /
       v         v         v
[Score = Corr*4 - Incorr*1]
               |
               v
[Print Student Scorecard Row]
```

## 6. Pseudocode
```
BEGIN
  SET key = "ABCDABCDAB"
  SET responses = [("R01", "Kiran", "ABCDABCDAB"), ("R02", "Neha", "AB-DABC-AB"), ...]
  FOR EACH (roll, name, ans) IN responses DO
    SET corr = 0, incorr = 0, unans = 0
    FOR i FROM 0 TO LENGTH(key) - 1 DO
      IF ans[i] == "-" THEN SET unans = unans + 1
      ELSE IF ans[i] == key[i] THEN SET corr = corr + 1
      ELSE SET incorr = incorr + 1
    END FOR
    SET score = corr * 4 - incorr * 1
    PRINT roll, name, corr, incorr, unans, score
  END FOR
END
```

## 7. Python Source Code
```python
# Case Study 31: String-Based Examination Answer Evaluation
# Syllabus topics: Strings, Indexing, Loops, Conditionals, Tuples, Operators

answer_key = "ABCDABCDAB"
total_questions = len(answer_key)
max_marks = total_questions * 4

student_responses = [
    ("26CS01", "Kiran Kumar", "ABCDABCDAB"),
    ("26CS02", "Neha Gupta", "AB-DABC-AB"),
    ("26CS03", "Arjun Reddy", "ACCDABBD--"),
    ("26CS04", "Pooja Hegde", "DCBADCBADC"),
    ("26CS05", "Siddharth M", "ABCDAB----")
]

print("=" * 84)
print(f"AUTOMATED OMR ANSWER EVALUATION | KEY: {answer_key} (Max Marks: {max_marks})")
print("=" * 84)
print(f"{'Roll No':<9}{'Name':<15}{'Correct':<9}{'Wrong':<8}{'Blank':<8}{'Score':<8}{'Pct(%)':<9}{'Result'}")
print("-" * 84)

passed_students = 0

for record in student_responses:
    roll, name, resp = record
    if len(resp) != total_questions:
        print(f"{roll:<9}{name:<15}INVALID RESPONSE LENGTH")
        continue

    correct = 0
    incorrect = 0
    unanswered = 0

    for i in range(total_questions):
        ch = resp[i].upper()
        if ch == "-":
            unanswered += 1
        elif ch == answer_key[i]:
            correct += 1
        else:
            incorrect += 1

    score = (correct * 4) - (incorrect * 1)
    percentage = (score / max_marks) * 100.0
    status = "PASS" if score >= 20 else "FAIL"
    if status == "PASS":
        passed_students += 1

    print(f"{roll:<9}{name:<15}{correct:<9}{incorrect:<8}{unanswered:<8}{score:<8}{percentage:<9.1f}{status}")

print("-" * 84)
print(f"Total Evaluated: {len(student_responses)} | Passed: {passed_students} | Failed: {len(student_responses) - passed_students}")
print("=" * 84)
```

## 8. Test Cases
| Test Case | Response String | Correct / Wrong / Blank | Expected Score & Result |
| :--- | :--- | :--- | :--- |
| TC-01 (All Correct) | `ABCDABCDAB` | 10 / 0 / 0 | 40 (100.0%) - PASS |
| TC-02 (With Blanks) | `AB-DABC-AB` | 8 / 0 / 2 | 32 (80.0%) - PASS |
| TC-03 (Negative Marking) | `DCBADCBADC` | 0 / 10 / 0 | -10 (-25.0%) - FAIL |

## 9. Output
```
====================================================================================
AUTOMATED OMR ANSWER EVALUATION | KEY: ABCDABCDAB (Max Marks: 40)
====================================================================================
Roll No  Name           Correct  Wrong   Blank   Score   Pct(%)   Result
------------------------------------------------------------------------------------
26CS01   Kiran Kumar    10       0       0       40      100.0    PASS
26CS02   Neha Gupta     8        0       2       32      80.0     PASS
26CS03   Arjun Reddy    6        2       2       22      55.0     PASS
26CS04   Pooja Hegde    0        10      0       -10     -25.0    FAIL
26CS05   Siddharth M    6        0       4       24      60.0     PASS
------------------------------------------------------------------------------------
Total Evaluated: 5 | Passed: 4 | Failed: 1
====================================================================================
```

## 10. Conclusion
String indexing and conditional counting accurately simulate OMR grading with negative
