class Student:
    def __init__(self, name, major, year):
        self.name = name
        self.major = major
        self.year = year
    
    def introduce(self):
        return f"My name is {self.name}, I study {self.major}, and I am a {self.year}."

minali = Student("Minali", "Applied Mathematics", "freshman")
print(minali.introduce())