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
