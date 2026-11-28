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
