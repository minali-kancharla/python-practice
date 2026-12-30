table = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90],
]

top_left = table[0][0] 
middle_value = table[1][1] 
bottom_right = table[2][2]  
print("Top-left:", top_left, "\n", "Middle:", middle_value, "\n", "Bottom-right:", bottom_right, "\n", )

for r_idx, row in enumerate(table):
    for c_idx, val in enumerate(row):
        print(f"Element at ({r_idx}, {c_idx}) = {val}")

row_sums = [sum(row) for row in table]
for i, total in enumerate(row_sums):
    print(f"Row {i} sum: {total}")