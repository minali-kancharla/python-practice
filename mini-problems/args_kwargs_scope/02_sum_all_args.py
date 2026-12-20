# sum all arguments

def sum_all(*args):
    total = 0
    for i in args:
        total += i
    return total

# Tests
print(sum_all())             # 0
print(sum_all(5))            # 5
print(sum_all(1, 2, 3, 4))   # 10
print(sum_all(2.5, 3.5))     # 6.0