from operator import add, sub

OPERATIONS = {"+": add, "-": sub}


def is_correct(equation: str, claimed: str) -> bool:
    symbol = "+" if "+" in equation else "-"
    value1, value2 = map(int, equation.split(symbol))
    return OPERATIONS[symbol](value1, value2) == int(claimed)


def filter_solutions() -> None:
    with (
        open("solutions.csv", encoding="utf-8") as source,
        open("correct.csv", "w", encoding="utf-8") as correct,
        open("incorrect.csv", "w", encoding="utf-8") as incorrect,
    ):
        for line in source:
            line = line.strip()
            if not line:
                continue

            _, equation, claimed = line.split(";")
            if is_correct(equation, claimed):
                correct.write(line + "\n")
            else:
                incorrect.write(line + "\n")


if __name__ == "__main__":
    filter_solutions()
