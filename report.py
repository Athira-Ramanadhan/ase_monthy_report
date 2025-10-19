def monthly_summary(income, expense):
    total_income = sum(income)
    total_expense = sum(expense)
    net = total_income - total_expense
    print(f"Total Income: {total_income}")
    print(f"Total Expense: {total_expense}")
    print(f"Net Savings: {net}")

monthly_summary([3000, 2000, 1500], [1200, 800, 600])
