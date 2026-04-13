number1 = int(input("Number 1: "))
number2 = int(input("Number 2: "))
operation = input("Operation: ")
operand = ""

if operation == "add":
    result = number1 + number2
    operand = "+"
elif operation == "multiply":
    result = number1 * number2
    operand = "*"
elif operation == "subtract":
    result = number1 - number2
    operand = "-"

if operand != "":
    print(f"{number1} {operand} {number2} = {result}")
