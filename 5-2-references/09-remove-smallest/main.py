def remove_smallest(numbers: list) -> None:
    if len(numbers) == 0:
        return

    smallest = numbers[0]
    smallest_idx = 0

    for idx in range(len(numbers)):
        if numbers[idx] < smallest:
            smallest_idx = idx
            smallest = numbers[idx]

    numbers.pop(smallest_idx)
