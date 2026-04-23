from math import sqrt

while True:
    number = float(input("Please type in a number: "))
    if number < 0:
        print("Invalid number")
        continue
    elif number == 0:
        print("Exiting...")
        break

    result = sqrt(number)
    print(result)
