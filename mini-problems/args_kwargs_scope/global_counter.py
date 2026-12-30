# Global Counter
#
# Define record_visit():
# - Use global visits.
# - Increase visits by 1.
# - Return the updated count.

visits = 0

def record_visit():
    global visits
    visits += 1
    return visits

print(record_visit())
print(record_visit())
print(record_visit())
print(record_visit())