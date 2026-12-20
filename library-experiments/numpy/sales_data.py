import numpy as np

sales = np.array([
    [120, 150, 130],
    [200, 180, 210],
    [90, 110, 100]
])

# each row is a store, and each column is a month

print("Total of all sales: $", np.sum(sales))
print("Average of all sales: $", np.mean(sales))
print("Highest sale: $", np.max(sales))
print("Lowest sale: $", np.min(sales))
print("Sales in second store: ", sales[1])