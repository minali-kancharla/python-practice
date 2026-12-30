# Count Passing Grades


def count_passing(*grades, passing_grade=60):
    passing_count = 0
    for i in grades:
        if i >= passing_grade:
            passing_count += 1
    return passing_count


# Tests
print(count_passing(80, 45, 90, 60))              # 3
print(count_passing(80, 45, 90, passing_grade=80)) # 2
print(count_passing())                            # 0