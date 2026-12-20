# Pack and Unpack a Tuple
#
# 1. Define collect(*args) to return a tuple.
# 2. Define multiply_three(a, b, c) to return
#    the product of the three numbers.
# 3. Pack 2, 3, and 4 into a tuple named values.
# 4. Pass values into multiply_three using *.

def collect(*args):
    return args

def multiply_three(a, b, c):
    return a * b * c


print(collect(2, 3, 4))       # (2, 3, 4)
print(multiply_three(2, 3, 4))  # 24

values = collect(2, 3, 4)
print(values)                  # (2, 3, 4)

print(multiply_three(*values)) # 24