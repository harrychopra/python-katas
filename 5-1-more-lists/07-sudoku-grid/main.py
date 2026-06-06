def row_correct(sudoku: list[list[int]], row_no: int) -> bool:
    row_pruned = [n for n in sudoku[row_no] if n != 0]
    return len(row_pruned) == len(set(row_pruned))


def column_correct(sudoku: list[list[int]], column_no: int) -> bool:
    col_pruned = [
        sudoku[row_no][column_no]
        for row_no in range(len(sudoku))
        if sudoku[row_no][column_no] != 0
    ]
    return len(col_pruned) == len(set(col_pruned))


def block_correct(sudoku: list[list[int]], row_no: int, column_no: int) -> bool:
    block_pruned = [
        sudoku[r][c]
        for r in range(row_no, row_no + 3)
        for c in range(column_no, column_no + 3)
        if sudoku[r][c] != 0
    ]
    return len(block_pruned) == len(set(block_pruned))


def sudoku_grid_correct(sudoku: list[list[int]]) -> bool:
    return (
        all(row_correct(sudoku, row_no) for row_no in range(len(sudoku)))
        and all(column_correct(sudoku, column_no) for column_no in range(len(sudoku)))
        and all(
            block_correct(sudoku, row_no, column_no)
            for row_no in range(0, len(sudoku), 3)
            for column_no in range(0, len(sudoku), 3)
        )
    )


if __name__ == "__main__":
    sudoku1 = [
        [9, 0, 0, 0, 8, 0, 3, 0, 0],
        [2, 0, 0, 2, 5, 0, 7, 0, 0],
        [0, 2, 0, 3, 0, 0, 0, 0, 4],
        [2, 9, 4, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 7, 3, 0, 5, 6, 0],
        [7, 0, 5, 0, 6, 0, 4, 0, 0],
        [0, 0, 7, 8, 0, 3, 9, 0, 0],
        [0, 0, 1, 0, 0, 0, 0, 0, 3],
        [3, 0, 0, 0, 0, 0, 0, 0, 2],
    ]

    print(sudoku_grid_correct(sudoku1))

    sudoku2 = [
        [2, 6, 7, 8, 3, 9, 5, 0, 4],
        [9, 0, 3, 5, 1, 0, 6, 0, 0],
        [0, 5, 1, 6, 0, 0, 8, 3, 9],
        [5, 1, 9, 0, 4, 6, 3, 2, 8],
        [8, 0, 2, 1, 0, 5, 7, 0, 6],
        [6, 7, 4, 3, 2, 0, 0, 0, 5],
        [0, 0, 0, 4, 5, 7, 2, 6, 3],
        [3, 2, 0, 0, 8, 0, 0, 5, 7],
        [7, 4, 5, 0, 0, 3, 9, 0, 1],
    ]

    print(sudoku_grid_correct(sudoku2))
