class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def birthday(self):
        self.age += 1

dog1 = Dog("Max", 3)
dog2 = Dog("Luna", 5)

dog1.birthday()

print(dog1.age) # 4
print(dog2.age) # 5
print("--------------")
class Counter:
    def __init__(self, count):
        self.count = count

    def increment(self):
        self.count += 1

    def display(self):
        return self.count

c1 = Counter(5)
c2 = Counter(10)

c1.increment() 
c1.increment() 
c2.increment() 

print(c1.display()) # 7
print(c2.display()) # 11