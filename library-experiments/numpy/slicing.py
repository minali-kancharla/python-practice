import numpy as np

num = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90, 100])

'''
A. [30 40 50 60 70]
B. [20 40 60 80 100]
C. [100 90 80 70 60 50 40 30 20 10]
D. [10 30 50 70 90]
'''

print("A: ", num[2:7]) # starts at index 2 and ends at index 7
print("B: ", num[1:10:2]) # starts at index 1 and ends at index 10, moves by 2
print("C: ", num[::-1]) # starts at index -1 and moves back
print("D: ", num[2:9:2]) # starts at index 2 and ends at index 9, moved by 2