def daily_allowance(total_budget, days):
    return total_budget / days

budget = float(input("Enter total budget: "))
days = int(input("Enter number of days: "))

if days == 0:
    print("Days cannot be zero")
else:
    result = daily_allowance(budget, days)
    print(f"Daily Allowance: ₹{result}")