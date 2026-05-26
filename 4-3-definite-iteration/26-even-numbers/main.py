def even_numbers(numbers: list[int]) -> list[int]:
    return [n for n in numbers if n % 2 == 0]


if __name__ == "__main__":
    my_list = [1, 2, 3, 4, 5]
    new_list = even_numbers(my_list)
    print("original", my_list)
    print("new", new_list)
