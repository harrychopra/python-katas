def transpose(matrix: list[list[int]]) -> None:
    transposed = []
    for cn in range(len(matrix[0])):
        row = [matrix[rn][cn] for rn in range(len(matrix))]
        transposed.append(row)
    matrix[:] = transposed


if __name__ == "__main__":
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9],
    ]
    transpose(matrix)
    print(matrix)

    matrix2 = [
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12],
    ]
    transpose(matrix2)
    print(matrix2)


# zip(*matrix) unpacks the rows so another option:
# `[list[nums] for nums in zip(*matrix)]`
