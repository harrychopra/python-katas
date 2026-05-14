def line(length: int, string: str) -> None:
    character = string[0] if string != " " else "*"
    print(character * length)


def square(width: int, character: str) -> None:
    for _ in range(width):
        line(width, character)


if __name__ == "__main__":
    square(5, "*")
    print()
    square(3, "o")
