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
