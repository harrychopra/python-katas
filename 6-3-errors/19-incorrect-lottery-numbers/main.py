LOTTERY_FILENAME = "lottery_numbers.csv"
FILTERED_FILENAME = "correct_numbers.csv"


def is_valid_line(line: str) -> bool:
    try:
        header, numbers_part = line.split(";")
        prefix, week_text = header.split(" ")
        int(week_text)
        numbers = [int(n) for n in numbers_part.split(",")]
    except ValueError:
        return False

    return (
        prefix == "week"
        and len(numbers) == 7
        and len(set(numbers)) == 7
        and all(1 <= n <= 39 for n in numbers)
    )


def write_lottery_nos(filename: str, lines: list[str]) -> None:
    with open(filename, "w", encoding="utf-8") as f:
        f.writelines(lines)


def filter_incorrect() -> None:
    try:
        with open(LOTTERY_FILENAME, encoding="utf-8") as f:
            lines = f.read().strip().splitlines()
    except FileNotFoundError:
        print("missing lottery numbers file:", LOTTERY_FILENAME)
        return

    correct_lines = [line + "\n" for line in lines if is_valid_line(line)]
    write_lottery_nos(FILTERED_FILENAME, correct_lines)


if __name__ == "__main__":
    filter_incorrect()
