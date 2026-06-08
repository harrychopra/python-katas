def print_sudoku(sudoku: list[list[int]]) -> None:
    for row_no, row in enumerate(sudoku):
        cells = ["_" if n == 0 else str(n) for n in row]
        groups = [" ".join(cells[i : i + 3]) for i in range(0, len(sudoku), 3)]
        print("  ".join(groups))
        if row_no % 3 == 2 and row_no != len(sudoku):
            print()


def copy_and_add(s: list[list[int]], rn: int, cn: int, num: int) -> list[list[int]]:
    sudoku_copy = [row[:] for row in s]
    sudoku_copy[rn][cn] = num
    return sudoku_copy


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
        [0, 0, 0, 0, 0, 0, 0, 0, 0],
    ]

    grid_copy = copy_and_add(sudoku, 0, 0, 2)
    print("Original:")
    print_sudoku(sudoku)
    print()
    print("Copy:")
    print_sudoku(grid_copy)
