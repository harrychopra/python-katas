def line(width: int, string: str = "*") -> None:
    print(string[0] * width)


def box(height: int, width: int, character: str) -> None:
    for _ in range(height):
        line(width, character)


def triangle(height: int, character: str) -> None:
    for i in range(1, height + 1):
        line(i, character)


def shape(height1: int, char1: str, height2: int, char2: str) -> None:
    triangle(height1, char1)
    box(height2, height1, char2)


if __name__ == "__main__":
    shape(5, "X", 3, "*")
    print()
    shape(2, "o", 4, "+")
    print()
    shape(3, ".", 0, ",")
