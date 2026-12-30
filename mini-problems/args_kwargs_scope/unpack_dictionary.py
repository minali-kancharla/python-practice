# Unpack a Dictionary

course_details = {
    "course": "CSE 20", 
    "units": 5
}

def course_info(course, units):
    return f"{course} is worth {units} units."

print(course_info(**course_details))