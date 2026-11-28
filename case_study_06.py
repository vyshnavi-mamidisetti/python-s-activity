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
