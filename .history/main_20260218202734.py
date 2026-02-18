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



print("===== STUDENT PERFORMANCE REPORT =====\n")

for student in students:
    avg = calculate_average(student)
    grade = assign_grade(avg)
    print(f"{student['name']} - Average: {avg:.2f} - Grade: {grade}")

top_student, top_avg = find_top_performer(students)

print("\nTop Performer:", top_student, f"({top_avg:.2f})")

