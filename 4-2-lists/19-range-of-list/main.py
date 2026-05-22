def range_of_list(numbers: list[int]) -> int:
    return max(numbers) - min(numbers)


if __name__ == "__main__":
    my_list = [1, 2, 3, 4, 5]
    result = range_of_list(my_list)
    print("The range of the list is", result)
