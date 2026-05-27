def distinct_numbers(numbers: list[int]) -> list[int]:
    unique_nums = []
    for n in numbers:
        if n not in unique_nums:
            unique_nums.append(n)
    return sorted(unique_nums)


if __name__ == "__main__":
    my_list = [3, 2, 2, 1, 3, 3, 1]
    print(distinct_numbers(my_list))  # [1, 2, 3]
