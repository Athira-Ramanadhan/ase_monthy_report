def monthly_summary(income, expense):
    if not all(isinstance(x, (int, float)) for x in income + expense):
        print("Error: Invalid input data")
        return
    total_income = sum(income)
    total_expense = sum(expense)
    net = total_income - total_expense
    print(f"Total Income: {total_income}")
    print(f"Total Expense: {total_expense}")
    print(f"Net Savings: {net}")
