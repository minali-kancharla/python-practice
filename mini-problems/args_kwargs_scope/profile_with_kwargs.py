# Create a Profile
#
# Return the dictionary containing all details.
#
# Then print:
# - The full dictionary
# - The student's name
# - The student's major
# - The type of the returned object

def create_profile(**details):
    return details

student = {
    "name": "Alex",
    "age": 18,
    "university": "UCSC",
    "major": "Applied Mathematics"
}

profile = create_profile(**student)

print(profile)
print(profile["name"])
print(profile['major'])
print(type(profile))