import numpy as np 

miles = np.array([3.1, 4.2, 2.8, 5.0, 3.7, 4.5, 6.0])

print(f"total miles: {np.sum(miles)}, miles")
print(f"average length of a run: {np.mean(miles)} miles")
print(f"longest run: {np.max(miles)} miles")
print(f"shortest run: {np.min(miles)} miles")
print(f"if each run was 10% longer: {miles*1.1}")
for i, distance in enumerate(miles, start=1):
    print(f"Run #{i}: {distance * 1.1:.2f} miles")