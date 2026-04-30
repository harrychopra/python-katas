limit = int(input("Limit: "))
num = 1
sum = 1
print(num, end="")
numbers = f"{num}"
while sum < limit:
    num += 1
    numbers += f" + {num}"
    sum += num
print(f"The consecutive sum: {numbers} = {sum}")
