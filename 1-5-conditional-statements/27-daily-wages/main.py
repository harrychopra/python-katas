hourly_rate = float(input("Hourly wage: "))
billable_hours = int(input("Hours worked: "))
workday = input("Day of the week: ")
rate_multiplier = 1

if workday == "Sunday":
    rate_multiplier = 2

wages_earned = hourly_rate * rate_multiplier * billable_hours

print(f"Daily wages: {wages_earned} euros")
