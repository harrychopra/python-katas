def factorials(n: int) -> dict[int, int]:
    result: dict[int, int] = {}
    current = 1
    for i in range(1, n + 1):
        current *= i
        result[i] = current
    return result


if __name__ == "__main__":
    k = factorials(5)
    print(k[1])
    print(k[3])
    print(k[5])
