# Calculate Tax

# Define calculate_tax(price).
# Return price * tax_rate.
#
# Do not use the global keyword.

tax_rate = 0.08

def calculate_tax(price):
    return price * tax_rate


print(calculate_tax(100))  # 8.0
print(calculate_tax(50))   # 4.0

# global isn't required because your function only reads 
# tax_rate; it doesn't reassign it.