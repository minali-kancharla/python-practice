def summarize_transactions(transactions):
    """
    Calculate summary statistics for a list of transactions.

    Returns:
        A dictionary containing total, count, and average.
    """
    try:
        for i in transactions:
            if i < 0:
                raise ValueError
        total = sum(transactions)
        count = len(transactions)
        average = f"{total / count:.2f}" if count > 0 else "0.00"

        if count <= 0:
            raise ValueError

        return {
            "total": total,
            "count": count,
            "average": average,
        }
        
    except (ValueError, TypeError):
        return "Error: All transactions must be numeric values."


print(summarize_transactions([10, 20, 30]))
print(summarize_transactions([5]))
print(summarize_transactions([]))
print(summarize_transactions([-5, 10]))
print(summarize_transactions([10, "20"]))
