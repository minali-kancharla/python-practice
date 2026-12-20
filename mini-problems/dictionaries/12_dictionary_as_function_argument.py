def remove_runs(text):
    new_text = ""
    count = 1
    start = 0

    for i in range(1, len(text)):
        if text[i] == text[i - 1]:
            count += 1
        else:
            if count < 3:
                new_text += text[start:i]
            start = i
            count = 1

    if count < 3:
        new_text += text[start:]

    return new_text

print(remove_runs('aaabcddd'))  # bc
print(remove_runs('AaaaaBCcccDEEE') == 'ABCD')
print(remove_runs('aaabcddd') == 'bc')
print(remove_runs('aabbcc') == 'aabbcc')
print(remove_runs('aaa') == '')
print(remove_runs('') == '')