# Print Keyword Details

def print_details(**kwargs):
    num_of_details = 0
    for key, value in kwargs.items():
        print(f"{key}: {value}")
        num_of_details += 1
    return num_of_details


print(print_details(name="Maya", major="Math", year=1))