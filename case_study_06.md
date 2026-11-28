# Case Study 27: Advanced Numeric Pattern Generator

## 1. Problem Statement
Produce a hollow diamond or symmetric numerical pattern based on user-specified dimensions, with validation for invalid dimensions and carefully aligned output.

## 2. Objectives
- Validate input dimension `N` (must be an integer between 3 and 9 inclusive).
- Generate a symmetric hollow numeric diamond using nested `for` loops.
- Ensure uniform spacing and alignment across both upper and lower halves.

## 3. Assumptions
- Input size `N = 5` (can be tested with invalid dimensions such as `N = 1` or `N = 12` before running valid `N = 5`).
- Row `i` (1 to `N`) prints leading spaces, the digit `i`, internal hollow spaces, and closing digit `i` (for `i > 1`).

## 4. Algorithm
1. Define test dimensions list `[1, 12, 5]` to demonstrate validation and generation.
2. For each dimension `n`, check if `3 <= n <= 9`. If not, print validation error.
3. For valid `n`, run an upper-half loop `i` from `1` to `n`.
4. Print `(n - i) * 2` leading spaces, followed by `i`.
5. If `i > 1`, print `(2 * i - 3) * 2 + 1` inner spaces followed by `i`.
6. Run a lower-half loop `i` from `n - 1` down to `1` using the exact same symmetric spacing formula.

## 5. Flowchart
```
[Start]
   |
   v
[Read Dimension N]
   |
   v
<3 <= N <= 9?> --No--> [Print Validation Error] --> [End]
   | Yes
   v
[Loop i = 1 to N: Print Upper Hollow Rows]
   |
   v
[Loop i = N-1 down to 1: Print Lower Hollow Rows]
   |
   v
[End]
```

## 6. Pseudocode
```
BEGIN
  SET n = 5
  IF n < 3 OR n > 9 THEN
    PRINT "Invalid dimension"
  ELSE
    FOR i FROM 1 TO n DO
      PRINT "  " * (n - i) + STR(i)
      IF i > 1 THEN
        PRINT "  " * (2 * i - 3) + " " + STR(i)
      END IF
    END FOR
    FOR i FROM n - 1 DOWNTO 1 DO
      SAME AS ABOVE
    END FOR
  END IF
END
```

## 7. Python Source Code
```python
# Case Study 27: Advanced Numeric Pattern Generator
# Syllabus topics: Pattern Generation, Nested Loops, Conditionals, String Concatenation & Repetition

test_dimensions = [2, 11, 5]

print("=" * 60)
print("SYMMETRIC HOLLOW NUMERIC DIAMOND GENERATOR")
print("=" * 60)

for n in test_dimensions:
    print(f"
Testing Dimension N = {n}:")
    if n < 3 or n > 9:
        print(f"  [ERROR] Invalid dimension {n}. Please supply N between 3 and 9.")
        continue

    # Upper half including middle row
    for i in range(1, n + 1):
        line = ""
        # Leading spaces
        for _ in range(n - i):
            line += "  "
        line += str(i)

        # Hollow interior and right-side mirror digit
        if i > 1:
            for _ in range(2 * i - 3):
                line += "  "
            line += " " + str(i)
        print(line)

    # Lower half (mirror)
    for i in range(n - 1, 0, -1):
        line = ""
        for _ in range(n - i):
            line += "  "
        line += str(i)

        if i > 1:
            for _ in range(2 * i - 3):
                line += "  "
            line += " " + str(i)
        print(line)
```

## 8. Test Cases
| Test Case | Input N | Expected Output |
| :--- | :--- | :--- |
| TC-01 (Below min) | N = 2 | Validation error message |
| TC-02 (Above max) | N = 11 | Validation error message |
| TC-03 (Valid diamond) | N = 5 | Symmetric 9-row hollow numeric diamond from 1..5..1 |

## 9. Output
```
============================================================
SYMMETRIC HOLLOW NUMERIC DIAMOND GENERATOR
============================================================

Testing Dimension N = 2:
  [ERROR] Invalid dimension 2. Please supply N between 3 and 9.

Testing Dimension N = 11:
  [ERROR] Invalid dimension 11. Please supply N between 3 and 9.

Testing Dimension N = 5:
        1
      2   2
    3       3
  4           4
5               5
  4           4
    3       3
      2   2
        1
```

## 10. Conclusion
Nested loop counters and calculated whitespace padding produce an accurately aligned hollow symmetric numeric diamond with input boundary protection.
