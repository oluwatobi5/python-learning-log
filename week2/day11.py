# Semester Expense Tracker

counter = 0
total_expense = 0

while counter < 5:
    expense_of_the_day = float(input("Spending amount of the day: ").strip())
    total_expense += expense_of_the_day
    counter += 1

daily_average = total_expense / 5

print()
print(f"Total Spent: ₦{total_expense:.2f}")
print(f"Daily Spending Average: ₦{daily_average:.2f}")
