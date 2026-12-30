# count arguments

def count_arguments(*args):
    count = 0
    for i in args:
        count += 1
    return count


# Tests
print(count_arguments())                 # 0
print(count_arguments("apple"))          # 1
print(count_arguments(1, 2, 3, 4, 5))   # 5