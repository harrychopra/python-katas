def line(length: int, string: str) -> None:
    character = string[0] if string != " " else "*"
    print(character * length)


def box_of_hashes(size: int) -> None:
    for _ in range(size):
        line(10, "#")


if __name__ == "__main__":
    box_of_hashes(5)
    print()
    box_of_hashes(2)
