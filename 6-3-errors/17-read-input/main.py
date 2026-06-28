def read_input(msg: str, min_value: int, max_value: int) -> int:
    while True:
        try:
            number = int(input(msg))
        except ValueError:
            pass
        else:
            if number >= min_value and number <= max_value:
                return number
        print(f"You must type in an integer between {min_value} and {max_value}")


if __name__ == "__main__":
    number = read_input("Please type in a number: ", 5, 10)
    print("You typed in:", number)
