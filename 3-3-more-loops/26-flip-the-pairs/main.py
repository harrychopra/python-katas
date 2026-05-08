num = int(input("Please type in a number: "))
prev = 0
for n in range(1, num + 1, 2):
    if n + 1 <= num:
        print(n + 1)
    print(n)
