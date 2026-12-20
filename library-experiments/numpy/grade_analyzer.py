import numpy as np

grades = np.array([87, 92, 78, 95, 88, 72, 91])

print("Average grade: ", np.round(np.mean(grades), 2))
print("Highest grade: ", np.max(grades))
print("Lowest grade: ", np.min(grades))
print("Total of all grades: ", np.sum(grades))