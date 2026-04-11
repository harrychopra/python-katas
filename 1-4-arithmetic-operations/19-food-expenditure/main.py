no_of_lunches = int(input("How many times a week do you eat at the student cafeteria? "))
lunch_cost = float(input("The price of a typical student lunch? "))
groceries_cost = float(input("How much money do you spend on groceries in a week? "))

weekly_expenditure = groceries_cost + lunch_cost * no_of_lunches
daily_expenditure = weekly_expenditure / 7

print("Average food expenditure:")
print(f"Daily: {daily_expenditure} euros")
print(f"Weekly: {weekly_expenditure} euros")
