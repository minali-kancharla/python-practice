scores = {
    "Alex": 85,
    "Jordan": 92,
    "Sam": 56,
    "Taylor": 68,
    "Morgan": 45
}

not_fail = 0
fail = 0
for student, score in scores.items():
    if score >= 70:
        not_fail += 1
        print(f"{student} passed and scored {score}")
    elif score <= 60:
        fail += 1

print(f"number of students that scores at least 70: {not_fail}")
print(f"number of students that failed: {fail}")