def line(length: int, string: str) -> None:
    character = string[0] if string != " " else "*"
    print(character * length)


def square_of_hashes(size: int) -> None:
    for _ in range(size):
        line(size, "#")


if __name__ == "__main__":
    square_of_hashes(5)
    print()
    square_of_hashes(3)
