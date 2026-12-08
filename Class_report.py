# class_report.py
# Student Class Report using a list of dictionaries

# ---------- Step 1: The dataset ----------
students = [
    {"name": "Alice", "math": 80, "science": 70},
    {"name": "Brian", "math": 55, "science": 60},
    {"name": "Carol", "math": 90, "science": 88},
    {"name": "David", "math": 45, "science": 50},
    {"name": "Eva",   "math": 75, "science": 65},
]

PASS_MARK = 50  # change this one number if the pass mark changes

# ---------- Step 2: Add average and status to each record ----------
for student in students:
    student["average"] = (student["math"] + student["science"]) / 2
    student["status"] = "Pass" if student["average"] >= PASS_MARK else "Fail"

# ---------- Step 3: Print the class report ----------
print("\n===== CLASS REPORT =====")
for student in students:
    print(f"{student['name']:<8} | Avg: {student['average']:.1f} | {student['status']}")
print("========================")

# ---------- Step 4: Class-level insights ----------
total_students = len(students)

# Class average = mean of every student's average
class_average = sum(s["average"] for s in students) / total_students

# Highest scoring student (the one with the biggest average)
top_student = max(students, key=lambda s: s["average"])

# Pass and fail counts
passed = sum(1 for s in students if s["status"] == "Pass")
failed = total_students - passed

# Subject totals (and averages, as a bonus)
math_total = sum(s["math"] for s in students)
science_total = sum(s["science"] for s in students)

print("\n===== CLASS INSIGHTS =====")
print(f"Total students  : {total_students}")
print(f"Class average   : {class_average:.1f}")
print(f"Top student     : {top_student['name']} ({top_student['average']:.1f})")
print(f"Passed          : {passed}")
print(f"Failed          : {failed}")
print(f"Math total      : {math_total} (avg {math_total / total_students:.1f})")
print(f"Science total   : {science_total} (avg {science_total / total_students:.1f})")
print("==========================")

# ---------- Step 5: Show the updated records ----------
# Each dictionary now carries its own "average" and "status" keys
print("\nUpdated records:")
for student in students:
    print(student)