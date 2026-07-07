# -*- coding: utf-8 -*-
"""
Created on Tue Jul  7 10:18:37 2026

@author: bhara
"""


n = int(input("Enter number of students: "))

students = []
class_total_percentage = 0
highest_percentage = -1

for i in range(n):
    print(f"\nEnter details of Student {i+1}")
    name = input("Student Name: ")

    marks = []
    total = 0

    print("Enter marks of 5 subjects:")
    for j in range(5):
        mark = int(input())
        marks.append(mark)
        total += mark

    percentage = total / 5

    # Grade Calculation
    if percentage >= 90:
        grade = 'A'
    elif percentage >= 80:
        grade = 'B'
    elif percentage >= 70:
        grade = 'C'
    elif percentage >= 60:
        grade = 'D'
    else:
        grade = 'F'

    students.append({
        "name": name,
        "total": total,
        "percentage": percentage,
        "grade": grade
    })

    class_total_percentage += percentage

    if percentage > highest_percentage:
        highest_percentage = percentage


print("\n========== STUDENT REPORT ==========")
for s in students:
    print(f"Name       : {s['name']}")
    print(f"Total      : {s['total']}")
    print(f"Percentage : {s['percentage']:.2f}%")
    print(f"Grade      : {s['grade']}")
    print()


print("========== TOPPER(S) ==========")
for s in students:
    if s["percentage"] == highest_percentage:
        print(f"{s['name']} - {s['percentage']:.2f}%")

# Display Class Average
class_average = class_total_percentage / n
print(f"\nClass Average Percentage: {class_average:.2f}%")