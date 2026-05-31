def longest_series_of_neighbours(numbers: list[int]) -> int:
    if not numbers:
        return 0

    longest = current = 1

    for i in range(1, len(numbers)):
        if abs(numbers[i] - numbers[i - 1]) == 1:
            current += 1
            longest = max(longest, current)
        else:
            current = 1
    return longest


if __name__ == "__main__":
    my_list = [1, 2, 5, 7, 6, 5, 6, 3, 4, 1, 0]
    print(longest_series_of_neighbours(my_list))

    my_list = [1, 2, 3, 4, 1, 2, 3, 4, 5]
    print(longest_series_of_neighbours(my_list))

    my_list = []
    print(longest_series_of_neighbours(my_list))
