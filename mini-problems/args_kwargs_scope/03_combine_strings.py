# combine values

# Return all arguments combined into one string,
# with a space between each value.
#
# Convert every argument to a string.

def combine(*args):
    return " ".join(str(item) for item in args)


# Tests
print(combine("Hello", "world"))       # Hello world
print(combine("Score:", 95))            # Score: 95
print(combine("CSE", 20, "UCSC"))       # CSE 20 UCSC
print(combine())                        # ""