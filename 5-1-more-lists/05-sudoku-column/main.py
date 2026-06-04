# def column_correct(sudoku: list[list[int]], column_no: int) -> bool:
#     column = [row[column_no] for row in sudoku]
#     return all(column.count(n) <= 1 for n in range(1, 10))

# Simplified solution which checks for duplicates with a set
def column_correct(sudoku: list[list[int]], column_no: int) -> bool:
    column = [row[column_no] for row in sudoku if row[column_no] != 0]
    return len(column) == len(set(column))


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

    print(column_correct(sudoku, 0))
    print(column_correct(sudoku, 1))
