"""
Academic Assessment Analyzer

Reads student data from scores.csv and generates structured academic insights
including student performance, subject analysis, grade distribution,
and overall class evaluation.
"""

import csv

# ==============================
# LOAD DATA FROM scores.csv
# ==============================

students = []

with open("scores.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        student = {
            "name": row["name"],
            "math": int(row["math"]),
            "science": int(row["science"]),
            "english": int(row["english"])
        }
        students.append(student)

# ==============================
# CORE FUNCTIONS
# ==============================

def calculate_average(student):
    total = 0
    count = 0

    for subject, mark in student.items():
        if subject != "name":
            total += mark
            count += 1

    return total / count


def assign_grade(score):
    if score >= 85:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 50:
        return "C"
    else:
        return "Fail"


def subject_wise_grades(student):
    grades = {}
    for subject, mark in student.items():
        if subject != "name":
            grades[subject] = assign_grade(mark)
    return grades


def find_top_performer(students):
    top_student = None
    highest_avg = 0

    for student in students:
        avg = calculate_average(student)
        if avg > highest_avg:
            highest_avg = avg
            top_student = student["name"]

    return top_student, highest_avg


def subject_analysis(students):
    subjects = {}

    for student in students:
        for subject, mark in student.items():
            if subject != "name":
                if subject not in subjects:
                    subjects[subject] = []
                subjects[subject].append(mark)

    subject_averages = {}
    for subject, marks in subjects.items():
        subject_averages[subject] = sum(marks) / len(marks)

    lowest_subject = min(subject_averages, key=subject_averages.get)

    return subject_averages, lowest_subject


def grade_distribution(students):
    distribution = {"A": 0, "B": 0, "C": 0, "Fail": 0}

    for student in students:
        avg = calculate_average(student)
        grade = assign_grade(avg)
        distribution[grade] += 1

    return distribution


def class_performance_status(students):
    total_avg = 0

    for student in students:
        total_avg += calculate_average(student)

    class_avg = total_avg / len(students)

    if class_avg >= 75:
        status = "Strong Class Performance"
    elif class_avg >= 50:
        status = "Moderate Class Performance"
    else:
        status = "Needs Academic Attention"

    return class_avg, status


# ==============================
# REPORT GENERATION
# ==============================

report_lines = []
report_lines.append("===== STUDENT PERFORMANCE REPORT =====\n")

weak_students = []

for student in students:
    avg = calculate_average(student)
    grade = assign_grade(avg)

    report_lines.append(f"{student['name']} - Average: {avg:.2f} - Grade: {grade}")

    subject_grades = subject_wise_grades(student)
    for subject, sub_grade in subject_grades.items():
        report_lines.append(f"   {subject.capitalize()}: {sub_grade}")

    if avg < 50:
        weak_students.append(student["name"])

    report_lines.append("")


top_student, top_avg = find_top_performer(students)
report_lines.append(f"Top Performer: {top_student} ({top_avg:.2f})\n")


subject_averages, lowest_subject = subject_analysis(students)

report_lines.append("Subject Performance:")
for subject, avg in subject_averages.items():
    report_lines.append(f"{subject.capitalize()} Average: {avg:.2f}")

report_lines.append(f"\nLowest Performing Subject: {lowest_subject.capitalize()}\n")


report_lines.append("Students Needing Attention:")
if weak_students:
    for student in weak_students:
        report_lines.append(f"- {student}")
else:
    report_lines.append("None")


distribution = grade_distribution(students)
report_lines.append("\nGrade Distribution:")
for grade, count in distribution.items():
    report_lines.append(f"{grade}: {count}")


class_avg, status = class_performance_status(students)
report_lines.append(f"\nOverall Class Average: {class_avg:.2f}")
report_lines.append(f"Class Performance Status: {status}")


# ==============================
# PRINT TO TERMINAL
# ==============================

for line in report_lines:
    print(line)


# ==============================
# WRITE TO report.txt
# ==============================

with open("report.txt", "w") as file:
    for line in report_lines:
        file.write(line + "\n")
t