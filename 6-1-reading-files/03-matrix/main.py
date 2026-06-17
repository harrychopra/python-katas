def read_matrix() -> list[list[int]]:
    with open("matrix.txt") as f:
        return [[int(num) for num in line.strip().split(",")] for line in f]


def row_sums() -> list[int]:
    matrix = read_matrix()
    return [sum(row) for row in matrix]


def matrix_sum() -> int:
    return sum(row_sums())


def matrix_max() -> int:
    matrix = read_matrix()
    return max(num for row in matrix for num in row)


if __name__ == "__main__":
    print(matrix_sum())
    print(matrix_max())
