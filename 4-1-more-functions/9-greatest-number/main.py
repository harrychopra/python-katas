def greatest_number(x: int, y: int, z: int) -> int:
    g = x if x > y or x == y else y
    return g if g > z else z  # ruff: ignore[if-expr-min-max]


if __name__ == "__main__":
    print(greatest_number(3, 4, 1))  # 4
    print(greatest_number(99, -4, 7))  # 99
    print(greatest_number(0, 0, 0))  # 0
