def chessboard(size: int) -> None:
    for i in range(1, size + 1):
        pair = "01" if i % 2 == 0 else "10"
        row = pair * ((size + 1) // 2)
        print(row[:size])


if __name__ == "__main__":
    chessboard(3)
    print()
    chessboard(6)
