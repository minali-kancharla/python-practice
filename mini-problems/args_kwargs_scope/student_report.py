# Student Report

# Every time create_report() is called:
# 1. Increment the global report_count.
# 2. Print the report number.
# 3. Print the student's name.
# 4. Print each detail as key: value.
# 5. Return the number of details.

report_count = 0

def create_report(name, **details):
    global report_count
    report_count += 1
    
    print(f"Report number: {report_count}")
    print(f"Student name: {name}")

    for key, value in details.items():
        print(f"{key}: {value}")
    return len(details)

a = {
    "name": "Maya",
    "major": "Applied Math",
    "university": "UCSC",
    "year": 1
}

print(create_report(**a))