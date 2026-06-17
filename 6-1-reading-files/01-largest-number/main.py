def largest() -> int:
    with open("numbers.txt") as f:
        return max(int(num) for num in f)


if __name__ == "__main__":
    print(largest())
