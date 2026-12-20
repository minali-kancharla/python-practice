import numpy as np

returns = np.array([
    2.4, -1.2, 3.1, 0.8, -2.0, 1.7, 2.2, -0.5
])

print("Average monthly return: ", np.mean(returns))
print("Best monthly return: ", np.max(returns))
print("Worst monthly return: ", np.min(returns))
print("Total of the monthly returns: ", np.sum(returns))
print("Doubles returns: ", returns * 2)