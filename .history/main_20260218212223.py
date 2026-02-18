students = [
    {"name": "Arjun", "math": 45, "science": 60, "english": 55},
    {"name": "Rahul", "math": 80, "science": 75, "english": 85},
    {"name": "Sneha", "math": 30, "science": 40, "english": 35},
    {"name": "Priya", "math": 90, "science": 88, "english": 92}
]

def calculate_average(student):
    total = 0
    count = 0

    for subject, mark in student.items():
        if subject != "name":
            total += mark
            count += """
Academic Assessment Analyzer

This system analyzes student internal assessment marks and provides
insights such as average performance, grade classification,
top performer identification, subject-wise analysis,
grade distribution, and overall class performance status.
"""

students = [
    {"name": "Arjun", "math": 45, "science": 60, "english": 55},
    {"name": "Rahul", "math": 80, "science": 75, "english": 85},
    {"name": "Sneha", "math": 30, "science": 40, "english": 35},
    {"name": "Priya", "math": 90, "science": 88, "english": 92}
]


def calculate_average(student):
    total = 0
    count = 0

    for subject, mark in student.items():
        if subject != "name":
            total += mark
            count += 1

    return total / count


def assign_grade(average):
    if average >= 85:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 50:
        return "C"
    else:
        return "Fail"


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

print("===== STUDENT PERFORMANCE REPORT =====\n")

weak_students = []

for student in students:
    avg = calculate_average(student)
    grade = assign_grade(avg)

    print(f"{student['name']} - Average: {avg:.2f} - Grade: {grade}")

    if avg < 50:
        weak_students.append(student["name"])

top_student, top_avg = find_top_performer(students)

print(f"\nTop Performer: {top_student} ({top_avg:.2f})\n")

subject_averages, lowest_subject = subject_analysis(students)

print("Subject Performance:")
for subject, avg in subject_averages.items():
    print(f"{subject.capitalize()} Average: {avg:.2f}")

print(f"\nLowest Performing Subject: {lowest_subject.capitalize()}\n")

print("Students Needing Attention:")
if weak_students:
    for student in weak_students:
        print(f"- {student}")
else:
    print("None")

distribution = grade_distribution(students)

print("\nGrade Distribution:")
for grade, count in distribution.items():
    print(f"{grade}: {count}")

class_avg, status = class_performance_status(students)

print(f"\nOverall Class Average: {class_avg:.2f}")
print(f"Class Performance Status: {status}")


    return total / count


def assign_grade(average):
    if average >= 85:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 50:
        return "C"
    else:
        return "Fail"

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



print("===== STUDENT PERFORMANCE REPORT =====\n")

weak_students = []

for student in students:
    avg = calculate_average(student)
    grade = assign_grade(avg)

    print(f"{student['name']} - Average: {avg:.2f} - Grade: {grade}")

    if avg < 50:
        weak_students.append(student["name"])

top_student, top_avg = find_top_performer(students)

print(f"\nTop Performer: {top_student} ({top_avg:.2f})\n")

subject_averages, lowest_subject = subject_analysis(students)

print("Subject Performance:")
for subject, avg in subject_averages.items():
    print(f"{subject.capitalize()} Average: {avg:.2f}")

print(f"\nLowest Performing Subject: {lowest_subject.capitalize()}\n")

print("Students Needing Attention:")
if weak_students:
    for student in weak_students:
        print(f"- {student}")
else:
    print("None")
