from functools import cmp_to_key

match = [
    {"S.No": 1, "name": "Virat", "inning": 5, "run": 590, "wicket": 4},
    {"S.No": 2, "name": "Rohit", "inning": 3, "run": 59, "wicket": 2},
    {"S.No": 3, "name": "MS Dhoni", "inning": 7, "run": 990, "wicket": 7},
    {"S.No": 4, "name": "Abhishek", "inning": 3, "run": 440, "wicket": 6},
    {"S.No": 5, "name": "Sanju", "inning": 8, "run": 880, "wicket": 7}
]

name = input("Enter field: ")
order = input("Enter A/D: ")

def compare(a, b):
    if order == "a":
        if a[name] > b[name]:
            return 1
        elif a[name] < b[name]:
            return -1
        else:
            return 0
    else:
        if a[name] > b[name]:
            return -1
        elif a[name] < b[name]:
            return 1
        else:
            return 0
        
match.sort(key=cmp_to_key(compare))

for i in match:
    print(i)