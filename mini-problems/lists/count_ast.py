def first_last(x):
    return x[0] + x[-1]

# print(first_last("Python"))  # "Pn"
# print(first_last("Hello"))   # "Ho"

def first_three(s):
    return s[0:3]

# print(first_three("Computer"))  # "Com"
# print(first_three("Python"))    # "Pyt"

def remove_ends(s):
    return s[1:-1]

print(remove_ends("Python"))  # "ytho"
print(remove_ends("Hello"))   # "ell"