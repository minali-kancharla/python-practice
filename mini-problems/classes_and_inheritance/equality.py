class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

s1 = Student("Alex", 90)
s2 = Student("Alex", 90)

print(s1 == s2)