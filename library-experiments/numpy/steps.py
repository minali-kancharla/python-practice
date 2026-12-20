import numpy as np

steps = np.array([8200, 10400, 7600, 12000, 9500, 6800, 11000])

print("Total steps: ", np.sum(steps))
print("average daily steps: ", np.mean(steps))
print("Highest number of steps: ", np.max(steps))
print("Lowest number of steps: ", np.min(steps))
print("Difference between highest and lowest day: ", (np.max(steps)) - (np.min(steps)))