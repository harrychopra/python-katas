def read_fruits() -> dict[str, float]:
    fruits: dict[str, float] = {}
    with open("fruits.csv") as f:
        for line in f:
            fruit, price = line.strip().split(";")
            fruits[fruit] = float(price)
    return fruits


if __name__ == "__main__":
    fruits = read_fruits()
    print(fruits)
