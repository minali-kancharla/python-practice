# Problem 13: Debug the Function

report_count = 0


def make_report(name, **details):
    global report_count # added global becuase report_count is being reassigned locally
    report_count += 1

    print("Report:", report_count)
    print("Name:", name)

    for key, value in details.items(): # added .items()
        print(f"{key}: {value}")

    return details


profile = {
    "major": "Applied Math",
    "university": "UCSC",
    "year": 1
}

result = make_report("Maya", **profile)
print("Details count:", result)