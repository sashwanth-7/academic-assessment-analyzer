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




for student in students:
    avg = calculate_average(student)
    grade = assign_grade(avg)
    print(student["name"], "- Average:", round(avg, 2), "- Grade:", grade)
