num = int(input("Please type in a number: "))
for left in range(1, (num + 1) // 2 + 1):
    print(left)
    right = num - left + 1
    if right > left:
        print(right)
