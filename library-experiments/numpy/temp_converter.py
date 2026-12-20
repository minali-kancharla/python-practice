import numpy as np

temperatures = np.array([68, 72, 75, 71, 65, 70, 74])

celsius = (temperatures - 32) * (5/9)
print(f"F to C: {np.round(celsius, 2)}") 