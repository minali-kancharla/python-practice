def greet(name: str, greeting: str, punctuation: str) -> str:
    return f"{greeting}, {name}{punctuation}"


a = greet(name="Ada", greeting="Hello", punctuation="!")
b = greet(punctuation="!", name="Ada", greeting="Hello")
c = greet(greeting="Hello", punctuation="!", name="Ada")

assert a == b == c
print(a)  