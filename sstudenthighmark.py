# Program to find student with highest marks

students = {
    "Rahul": 85,
    "Amit": 92,
    "Sneha": 78,
    "Pooja": 95,
    "Ravi": 88
}

print("Student marks:", students)

top_student = ""
highest_marks = 0

for name in students:
    if students[name] > highest_marks:
        highest_marks = students[name]
        top_student = name

print("Top student is:", top_student)
print("Highest marks are:", highest_marks)