def expense_analyzer(categories, expenses):
    
    spending = {}
    for category, expense in zip(categories, expenses):
        spending[category] = expense

    total = 0        
    for category, expense in spending.items():
        total += float(expense)

    if total == 0:
        return "No spending to analyze."

    print(f"Total spending: ${total:.2f}")
    print("Spending by category:")

    for category, expense in spending.items():
        print(f"{category}: ${float(expense):.2f} ({(float(expense)/total)*100:.2f}%)")

    largest_category = max(spending, key=spending.get)
    return f"Largest expense: {largest_category} (${spending[largest_category]:.2f})"

categories = ["Food", "Transport", "Entertainment", "Utilities"]
expenses = [250.75, 120.50, 300.00, 150.25]

print(expense_analyzer(categories, expenses))