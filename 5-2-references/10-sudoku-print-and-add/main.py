def print_sudoku(sudoku: list[list[int]]) -> None:
    for row_no, cells in enumerate(sudoku):
        cells = ["_" if n == 0 else str(n) for n in cells]
        groups = [" ".join(cells[i : i + 3]) for i in range(0, len(cells), 3)]
        print("  ".join(groups))
        if row_no % 3 == 2 and row_no != len(sudoku) - 1:
            print()


def add_number(sudoku: list, row_no: int, column_no: int, number: int) -> None:
    sudoku[row_no][column_no] = number


if __name__ == "__main__":
    sudoku = [
        [0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0]
    ]

    print_sudoku(sudoku)
    add_number(sudoku, 0, 0, 2)
    add_number(sudoku, 1, 2, 7)
    add_number(sudoku, 5, 7, 3)
    print()
    print("Three numbers added:")
    print()
    print_sudoku(sudoku)
