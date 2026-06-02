def count_matching_elements(my_matrix: list[list[int]], element: int) -> int:
    return sum(row.count(element) for row in my_matrix)


if __name__ == "__main__":
    m = [[1, 2, 1], [0, 3, 4], [1, 0, 0]]
    print(count_matching_elements(m, 1))
