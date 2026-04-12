name = input("Please tell me your name: ")

if name != "Jerry":
    soup_servings = int(input("How many portions of soup? "))
    soup_price = 5.90
    total_cost = soup_price * soup_servings

    print(f"The total cost is {total_cost}")

print("Next please!")
