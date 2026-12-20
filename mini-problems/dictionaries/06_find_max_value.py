scores = {
    "Alex": 85,
    "Jordan": 92,
    "Sam": 76,
    "Taylor": 92,
    "Morgan": 88
}

highest_score = 0
student_highest = []
for student, score in scores.items():
    if score > highest_score:
        highest_score = score
        student_highest = student
    elif score == highest_score:
        print(f"{student} and {student_highest} tied and both scored {score}")

print(f"{student_highest} scored the highest score of {highest_score}.")
