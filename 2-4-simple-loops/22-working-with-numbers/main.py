sum_total = 0
count = 0
neg_count = 0

print("Please type in integer numbers. Type in 0 to finish.")

while True:
    number = int(input("Number: "))
    if number == 0:
        break

    sum_total += number
    count += 1
    if number < 0:
        neg_count += 1


mean = sum_total / count
print(f"Numbers typed in {count}")
print(f"The sum of the numbers is {sum_total}")
print(f"The mean of the numbers is {mean}")
print(f"Positive numbers {count - neg_count}")
print(f"Negative numbers {neg_count}")
