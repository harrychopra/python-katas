numbers = []
while True:
    print("The list is now", numbers)
    op = input("a(d)d, (r)emove or e(x)it: ")
    if op == "x":
        break
    elif op == "d":
        numbers.append(len(numbers) + 1)
    elif op == "r":
        numbers.pop()
print("Bye!")
