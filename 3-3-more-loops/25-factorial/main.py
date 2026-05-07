while True:
    num = int(input("Please type in a number: "))
    if num < 1:
        break
    factorial = 1
    for n in range(2, num + 1):
        factorial *= n
    print(f"The factorial of the number {num} is {factorial}")
print("Thanks and bye!")
