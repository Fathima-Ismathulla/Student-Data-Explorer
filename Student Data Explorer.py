
import pandas as pd

# ==================================
# 1. CREATE PANDAS SERIES
# ==================================

student_names = pd.Series(
    ["Amal", "Kamal", "Nimal", "Sunil", "John"],
    index=["S001", "S002", "S003", "S004", "S005"]
)

ages = pd.Series(
    [20, 21, 19, 22, 20],
    index=["S001", "S002", "S003", "S004", "S005"]
)

python_marks = pd.Series(
    [85, 65, 92, 55, 78],
    index=["S001", "S002", "S003", "S004", "S005"]
)

ai_marks = pd.Series(
    [90, 70, 88, 60, 82],
    index=["S001", "S002", "S003", "S004", "S005"]
)

# ==================================
# 2. DISPLAY ALL STUDENTS
# ==================================

print("\n" + "=" * 55)
print("             STUDENT DATA EXPLORER")
print("=" * 55)

students = pd.DataFrame({
    "Student Name": student_names,
    "Age": ages,
    "Python Marks": python_marks,
    "AI Marks": ai_marks
})

print("\n  ALL STUDENTS DETAILS")
print("-" * 55)
print(students.to_string())

# ==================================
# 3. CALCULATE TOTAL MARKS
# ==================================

total_marks = python_marks + ai_marks

print ("\n")
print("\n  TOTAL MARKS ")
print("-" * 55)
print(total_marks.to_string())

# ==================================
# 4. HIGHEST MARKS
# ==================================

print ("\n")
print("\n  HIGHEST PYTHON MARKS ")
print("-" * 55)

highest_student = python_marks.idxmax()

print("Student Name :", student_names[highest_student])
print("Student ID   :", highest_student)
print("Marks        :", python_marks.max())

print("\n")
print("\n  HIGHEST AI MARKS ")
print("-" * 55)

highest_ai_student = ai_marks.idxmax()

print("Student Name :", student_names[highest_ai_student])
print("Student ID   :", highest_ai_student)
print("Marks        :", ai_marks.max())


# ==================================
# 5. LOWEST MARKS
# ==================================

print ("\n")
print("\n  LOWEST PYTHON MARKS ")
print("-" * 55)

lowest_student = python_marks.idxmin()

print("Student Name :", student_names[lowest_student])
print("Student ID   :", lowest_student)
print("Marks        :", python_marks.min())

print("\n")
print("\n  LOWEST AI MARKS ")
print("-" * 55)

lowest_ai_student = ai_marks.idxmin()

print("Student Name :", student_names[lowest_ai_student])
print("Student ID   :", lowest_ai_student)
print("Marks        :", ai_marks.min())

# ==================================
# 6. AVERAGE MARKS
# ==================================

print ("\n")
print("\n  AVERAGE MARKS ")
print("-" * 55)

print("Python Average :", python_marks.mean())
print("AI Average     :", ai_marks.mean())

# ==================================
# 7. STUDENTS SCORING ABOVE 75
# ==================================

print ("\n")
print("\n  STUDENTS ABOVE 75 IN PYTHON ")
print("-" * 55)

above_75 = python_marks[python_marks > 75]

print(above_75.to_string())

print("\n")
print("\n  STUDENTS ABOVE 75 IN AI ")
print("-" * 55)

above_75_ai = ai_marks[ai_marks > 75]

print(above_75_ai.to_string())

# ==================================
# 8. NUMBER OF PASSING STUDENTS
# ==================================

print ("\n")
print("\n  PASSING STUDENTS ")
print("-" * 55)

passing_students = python_marks[python_marks >= 50]

print("Number of Passing Students :", len(passing_students))

# ==================================
# 9. CUSTOM INDEX EXAMPLE
# ==================================

print("\n")
print("\n  CUSTOM INDEX USING STUDENT IDs ")
print("-" * 55)

print("Student Name    :", student_names.loc["S003"])
print("Student Age     :", ages.loc["S003"])
print("Python Marks    :", python_marks.loc["S003"])
print("AI Marks        :", ai_marks.loc["S003"])

# ==================================
# 10. BONUS - AVERAGE MARKS
# ==================================

average_marks = (python_marks + ai_marks) / 2

print ("\n")
print("\n  STUDENT AVERAGE MARKS ")
print("-" * 55)

print(average_marks.to_string())

average_marks = (python_marks + ai_marks) / 2

print("\n")
print("\n  SUBJECT-WISE AVERAGE MARKS ")
print("-" * 55)

print("Python Average :", python_marks.mean())
print("AI Average     :", ai_marks.mean())


# ==================================
# 11. STUDENTS ABOVE 75 OVERALL
# ==================================

print ("\n")
print("\n  STUDENTS ABOVE 75 OVERALL ")
print("-" * 55)

print(average_marks[average_marks > 75].to_string())

# ==================================
# FINAL MESSAGE
# ==================================

print("\n" + "=" * 55)
print("       STUDENT DATA ANALYSIS COMPLETED")
print("=" * 55)
