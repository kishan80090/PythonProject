students = [
    {"name": "Ravi", "marks": 90},
    {"name": "Amit", "marks": 70},
    {"name": "Zoya", "marks": 90},
    {"name": "Meena", "marks": 70}
]

students.sort(key=lambda student: ( -student["marks"], student["name"]))

for student in students:
    print(student["name"], student["marks"])