import numpy as np

grades = np.array([
    [85, 90, 78],
    [92, 88, 95],
    [76, 84, 80]
])

print("Student 1's grade: ", np.round(np.mean(grades[0]), 2))
print("Student 2's Test 3 grade: ", grades[1, 2])
print("Everyone's Test 2 grades: ", grades[0:3, 1])
print("Student 3's first two grades: ", grades[2, 0:3])