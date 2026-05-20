numbers = []
while True:
    number = int(input("New item: "))
    if number == 0:
        break
    numbers.append(number)
    print("The list now:", numbers)
    print("The list in order:", sorted(numbers))
print("Bye!")
