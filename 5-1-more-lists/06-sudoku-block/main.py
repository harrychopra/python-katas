# def block_correct(sudoku: list[list[int]], row_no: int, column_no: int) -> bool:
#     rows = [sudoku[row_no + i][column_no : column_no + 3] for i in range(3)]
#     block = [n for row in rows for n in row if n != 0]
#     return len(block) == len(set(block))

# single comprehension
def block_correct(sudoku: list[list[int]], row_no: int, column_no: int) -> bool:
    block = [
        sudoku[r][c]
        for r in range(row_no, row_no + 3)
        for c in range(column_no, column_no + 3)
        if sudoku[r][c] != 0
    ]
    return len(block) == len(set(block))


if __name__ == "__main__":
    sudoku = [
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

    print(block_correct(sudoku, 0, 0))
    print(block_correct(sudoku, 1, 2))
