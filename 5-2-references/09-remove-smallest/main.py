# def remove_smallest(numbers: list) -> None:
#     if len(numbers) == 0:
#         return

#     smallest = numbers[0]
#     smallest_idx = 0

#     for idx in range(len(numbers)):
#         if numbers[idx] < smallest:
#             smallest_idx = idx
#             smallest = numbers[idx]

#     numbers.pop(smallest_idx)


# cpython
def remove_smallest(numbers: list) -> None:
    if numbers:
        numbers.remove(min(numbers))


if __name__ == "__main__":
    numbers = [2, 4, 6, 1, 3, 5]
    remove_smallest(numbers)
    print(numbers)
