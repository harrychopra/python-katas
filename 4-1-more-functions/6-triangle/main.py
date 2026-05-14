def line(length: int, string: str) -> None:
    character = string[0] if string != " " else "*"
    print(character * length)


def triangle(height: int) -> None:
    for i in range(1, height + 1):
        line(i, "#")


if __name__ == "__main__":
    triangle(5)
    print()
    triangle(3)
