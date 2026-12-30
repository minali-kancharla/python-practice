square = lambda x: x**2
print(square(5))  

multiply = lambda a, b: a * b
print(multiply(4, 3))  

pairs = [(1, 3), (4, 1), (2, 2)]
sorted_pairs = sorted(pairs, key=lambda item: item[1])
print(sorted_pairs)  