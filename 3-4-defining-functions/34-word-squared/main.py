def squared(txt: str, size: int) -> None:
    repeated = txt * (size**2 // len(txt) + 1)
    for i in range(size):
        idx = i * size
        print(repeated[idx : idx + size])


if __name__ == "__main__":
    squared("ab", 3)
    print()
    squared("aybabtu", 5)
