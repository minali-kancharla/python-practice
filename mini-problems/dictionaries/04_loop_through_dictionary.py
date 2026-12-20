scores = {
    "Alex": 85,
    "Jordan": 92,
    "Sam": 76,
    "Taylor": 89
}
count = 0
for student, score in scores.items():
    print(f"{student} scored {score}")
    count += 1

print(f"number of students: {count}")