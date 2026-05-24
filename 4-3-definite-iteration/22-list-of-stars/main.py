def list_of_stars(lengths: list[int]) -> None:
    for length in lengths:
        print("*" * length)


if __name__ == "__main__":
    list_of_stars([3, 7, 1, 1, 2])
