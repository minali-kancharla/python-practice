student = {
    "name": "Alex",
    "major": "Economics",
    "year": 1
}

if "major" in student:
    print("major in dictionary")

if "gpa" in student:
    print(gpa)
#else:
    #print("GPA not found")
else:
    student.get(gpa, default=None)