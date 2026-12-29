def count_categories(categories):
    """
    Count the frequency of each category.

    Returns:
        A dictionary mapping categories to their frequencies.
    """
    try:
        freq = {}
        unique = []
        for i in categories:    
            if not isinstance(i, str):
                raise TypeError
            unique.append(i.strip().lower())
            if i == "":
                raise ValueError
        for i in unique:
            if i not in freq:
                freq[i] = 1
            else:
                freq[i] += 1
        
        return freq

    except ValueError:
        return "ValueError: All categories must be strings."
    except TypeError:
        return "TypeError: All categories must be strings."

print(count_categories(["Stocks", "Bonds", "Stocks"])) # test_multiple_categories
print(count_categories(["Tech", "Tech", "Tech"])) # test_single_category
print(count_categories([])) # test_empty_list
print(count_categories(["Tech", " tech "])) # test_case_insensitivity_and_whitepsace
print(count_categories(["Tech", 123])) # test_non_string_category
print(count_categories(["Tech", ""])) # test_empty_string_category
