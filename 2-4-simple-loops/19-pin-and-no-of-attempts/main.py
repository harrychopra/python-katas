pin = "4321"
attempts = 0

while True:
    attempts += 1
    pin_input = input("PIN: ")
    if pin_input == pin:
        break
    print("Wrong")

if attempts == 1:
    print("Correct! It only took you one single attempt!")
else:
    print(f"Correct! It took you {attempts} attempts")
