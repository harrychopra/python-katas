def spruce(height: int) -> None:
    print("a spruce!")
    for i in range(1, height + 1):
        row = " " * (height - i) + "*" * (2 * i - 1)
        print(row)
    trunk = " " * (height - 1) + "*"
    print(trunk)


if __name__ == "__main__":
    spruce(3)
    print()
    spruce(5)
