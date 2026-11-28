# Case Study 29: Password Policy Validation Engine

## 1. Problem Statement
Evaluate sample password strings against minimum length, character-category, repetition, and prohibited-substring rules; explain each failed condition.

## 2. Objectives
- Inspect password strings character-by-character without regular expressions.
- Verify length (>= 8), uppercase, lowercase, digit, special character presence, no 3 consecutive identical characters, and no banned substrings.
- Output a detailed diagnostic breakdown of every violated rule.

## 3. Assumptions
- Allowed special characters: `!@#$%^&*()-_+=`.
- Prohibited substrings (case-insensitive): `password`, `admin`, `1234`, `qwerty`.
- Three or more identical consecutive characters (e.g., `aaa` or `111`) are disallowed.

## 4. Algorithm
1. Initialize list of sample passwords and banned substrings.
2. For each password, initialize boolean flags for uppercase, lowercase, digit, special char, and consecutive repetition.
3. Check if `len(pwd) >= 8`.
4. Loop through each character index `i` to classify character type and check if `pwd[i] == pwd[i+1] == pwd[i+2]`.
5. Convert password to lowercase and check if any banned substring appears in it.
6. Collect all failed conditions in a list; print `STRONG / VALID` if empty, else print every failed rule.

## 5. Flowchart
```
[Start]
   |
   v
[Loop: Next Password String] --Done--> [End]
   |
   v
[Check Length >= 8]
   |
   v
[Loop Characters: Count Upper, Lower, Digit, Special & 3x Repeat]
   |
   v
[Check Lowercase Password Against Banned Substrings]
   |
   v
<Any Rule Failed?> --No--> [Print VALID]
   | Yes
   v
[Print INVALID + List Every Failed Rule]
```

## 6. Pseudocode
```
BEGIN
  SET passwords = ["Campus@2026", "admin123", "Weakpass", "Good#999Pass"]
  SET banned = ["password", "admin", "1234", "qwerty"]
  FOR EACH pwd IN passwords DO
    SET failures = []
    IF LENGTH(pwd) < 8 THEN APPEND "Length < 8" TO failures
    SCAN characters for upper, lower, digit, special, and triple repeats
    CHECK if any word in banned is in LOWER(pwd)
    IF failures is empty THEN PRINT "VALID" ELSE PRINT failures
  END FOR
END
```

## 7. Python Source Code
```python
# Case Study 29: Password Policy Validation Engine
# Syllabus topics: Strings, String Methods, Loops, Conditionals, Lists

passwords = [
    "Campus@2026",
    "admin123",
    "onlylowercase",
    "Pass111#Word",
    "Qwerty@99",
    "Secur3!Key"
]

special_chars = "!@#$%^&*()-_+="
banned_words = ["password", "admin", "1234", "qwerty"]

print("=" * 76)
print("SECURITY PASSWORD POLICY VALIDATION ENGINE")
print("=" * 76)

for pwd in passwords:
    failures = []

    if len(pwd) < 8:
        failures.append("Minimum length of 8 characters not met")

    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False
    has_triple_repeat = False

    for i in range(len(pwd)):
        ch = pwd[i]
        if ch.isupper():
            has_upper = True
        elif ch.islower():
            has_lower = True
        elif ch.isdigit():
            has_digit = True
        elif ch in special_chars:
            has_special = True

        if i <= len(pwd) - 3:
            if pwd[i] == pwd[i + 1] and pwd[i + 1] == pwd[i + 2]:
                has_triple_repeat = True

    if not has_upper:
        failures.append("Missing uppercase letter (A-Z)")
    if not has_lower:
        failures.append("Missing lowercase letter (a-z)")
    if not has_digit:
        failures.append("Missing numeric digit (0-9)")
    if not has_special:
        failures.append("Missing special character (!@#$%^&*()-_+=)")
    if has_triple_repeat:
        failures.append("Contains 3 or more consecutive identical characters")

    lower_pwd = pwd.lower()
    for word in banned_words:
        if word in lower_pwd:
            failures.append(f"Contains prohibited substring ('{word}')")

    if len(failures) == 0:
        print(f"[PASS] '{pwd}' -> Valid strong password.")
    else:
        print(f"[FAIL] '{pwd}' -> {len(failures)} violation(s):")
        for reason in failures:
            print(f"       - {reason}")
```

## 8. Test Cases
| Test Case | Password String | Expected Outcome |
| :--- | :--- | :--- |
| TC-01 (Valid) | `Campus@2026` | PASS (meets all 6 criteria) |
| TC-02 (Banned + No Upper/Special) | `admin123` | FAIL: missing uppercase, missing special, contains 'admin' |
| TC-03 (Triple Repeat) | `Pass111#Word` | FAIL: contains 3 consecutive identical characters ('111') |

## 9. Output
```
============================================================================
SECURITY PASSWORD POLICY VALIDATION ENGINE
============================================================================
[PASS] 'Campus@2026' -> Valid strong password.
[FAIL] 'admin123' -> 3 violation(s):
       - Missing uppercase letter (A-Z)
       - Missing special character (!@#$%^&*()-_+=)
       - Contains prohibited substring ('admin')
[FAIL] 'onlylowercase' -> 3 violation(s):
       - Missing uppercase letter (A-Z)
       - Missing numeric digit (0-9)
       - Missing special character (!@#$%^&*()-_+=)
[FAIL] 'Pass111#Word' -> 1 violation(s):
       - Contains 3 or more consecutive identical characters
[FAIL] 'Qwerty@99' -> 1 violation(s):
       - Contains prohibited substring ('qwerty')
[PASS] 'Secur3!Key' -> Valid strong password.
```

## 10. Conclusion
Character-level string traversal and substring scanning accurately audit password strength and provide actionable feedback for every policy failure.
