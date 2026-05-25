def sum_of_positives(numbers: list[int]) -> int:
    return sum(n for n in numbers if n > 0)


if __name__ == "__main__":
    my_list = [1, -2, 3, -4, 5]
    result = sum_of_positives(my_list)
    print("The result is", result)
