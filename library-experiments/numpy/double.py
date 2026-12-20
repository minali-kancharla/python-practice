import numpy as np

prices = np.array([12.99, 8.50, 15.75, 23.00, 6.25])

print("Double: ", prices * 2)
print("Add 5: ", prices + 5)
print("Average price: ", np.round(np.mean(prices), 2))