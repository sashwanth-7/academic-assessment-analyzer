Academic Assessment Analyzer
📌 Problem Statement

An academic department tracks internal assessment marks across multiple subjects.
Currently, marks are stored without structured analysis, making it difficult for faculty to identify students needing attention, evaluate subject trends, or assess overall class performance.

This project builds a Python-based analytical system that organizes student marks and generates meaningful academic insights to support data-driven decision-making.

🚀 Features

Calculates average marks for each student

Assigns overall grade (A, B, C, Fail)

Displays subject-wise grades for each student

Identifies top performer

Detects students needing academic attention (average < 50)

Performs subject-wise performance analysis

Identifies lowest performing subject

Generates grade distribution summary

Evaluates overall class performance status

🧠 Approach

Student data is stored using a list of dictionaries.

Modular functions are used to maintain clean structure and separation of logic:

calculate_average() → Computes student average

assign_grade() → Classifies performance

subject_wise_grades() → Assigns grades per subject

find_top_performer() → Identifies highest scorer

subject_analysis() → Computes subject averages

grade_distribution() → Summarizes grade categories

class_performance_status() → Evaluates overall class health

The system transforms raw academic marks into structured performance insights at:

Student level

Subject level

Class level

📊 Sample Output

The program generates a structured performance report including:

Student averages and overall grades

Subject-wise grades per student

Top performer identification

Subject-wise average performance

Lowest performing subject

Students requiring academic attention

Grade distribution summary

Overall class performance status

Refer to sample_output.txt for example output.

Execution screenshot is attached as execution_screenshot.png.

▶️ How to Run

Install Python 3.13.2 (or compatible version)

Open terminal in project folder

Run:

python main.py


The complete student performance report will be displayed in the terminal.

📌 Conclusion

The Academic Assessment Analyzer demonstrates structured academic performance evaluation using core Python concepts. The system integrates individual assessment, subject-level analysis, and class-level performance evaluation into a single streamlined reporting framework.