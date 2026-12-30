square = []
for i in range(21):
    square.append(i ** 2)

even_sqaures = []
for i in square:
    if i % 2 == 0:
        even_sqaures.append(i)

farenheit = []
for i in square:
    farenheit.append(((i * 9/5) + 32))

print(square)
print(even_sqaures)
print(farenheit)
