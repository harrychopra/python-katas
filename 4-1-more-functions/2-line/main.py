def line(length: int, string: str) -> None:
    character = string[0] if string != "" else "*"
    print(character * length)


if __name__ == "__main__":
    line(7, "%")
    line(10, "LOL")
    line(3, "")
