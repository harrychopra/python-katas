def times_ten(start_index: int, end_index: int) -> dict[int, int]:
    return {n: n * 10 for n in range(start_index, end_index + 1)}


if __name__ == "__main__":
    d = times_ten(3, 6)
    print(d)
