students = [
    ("Amit", 70),
    ("Ravi", 90),
    ("Zoya", 85),
    ("Meena", 60)
]

students.sort(key=lambda student: student[1])

print(students)