def mma(list):
    minimum = min(list)
    maximum = max(list)
    average = sum(list) / len(list)
    return (
        f"min: {minimum}", 
        f"max: {maximum}", 
        f"avg: {average}",
    )
a = mma([1, 2, 3, 64, 67, 52, 33, 66])
print(a)