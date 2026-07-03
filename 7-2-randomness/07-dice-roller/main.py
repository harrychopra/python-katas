import random

DICE = {
    "A": [3, 3, 3, 3, 3, 6],
    "B": [2, 2, 2, 5, 5, 5],
    "C": [1, 4, 4, 4, 4, 4],
}


def roll(die: str) -> int:
    if die not in DICE:
        raise ValueError(f"unknown die: {die!r}")
    return random.choice(DICE[die])


def play(die1: str, die2: str, times: int) -> tuple[int, int, int]:
    die1_wins = 0
    die2_wins = 0
    draws = 0

    for _ in range(times):
        number1 = roll(die1)
        number2 = roll(die2)

        if number1 > number2:
            die1_wins += 1
        elif number2 > number1:
            die2_wins += 1
        else:
            draws += 1

    return die1_wins, die2_wins, draws


if __name__ == "__main__":
    for _ in range(20):
        print(roll("A"), " ", end="")
    print()
    for _ in range(20):
        print(roll("B"), " ", end="")
    print()
    for _ in range(20):
        print(roll("C"), " ", end="")
    print()

    result = play("A", "C", 1000)
    print(result)
    result = play("B", "B", 1000)
    print(result)
