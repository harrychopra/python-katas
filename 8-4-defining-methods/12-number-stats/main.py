class NumberStats:
    def __init__(self) -> None:
        # (If dataclass:) numbers: list[int] = field(default_factory=list)
        self.numbers: list[int] = []

    def add_number(self, num: int) -> None:
        self.numbers.append(num)

    def count_numbers(self) -> int:
        return len(self.numbers)

    def get_sum(self) -> int:
        return sum(self.numbers)

    def average(self) -> float:
        return 0 if len(self.numbers) == 0 else self.get_sum() / len(self.numbers)


def main() -> None:
    stats = NumberStats()
    evens = NumberStats()
    odds = NumberStats()

    print("Please type in integer numbers:")

    while True:
        number = int(input())
        if number == -1:
            break

        stats.add_number(number)

        if number % 2 == 0:
            evens.add_number(number)
        else:
            odds.add_number(number)

    print("Sum of numbers:", stats.get_sum())
    print("Mean of numbers:", stats.average())
    print("Sum of even numbers:", evens.get_sum())
    print("Sum of odd numbers:", odds.get_sum())


main()


# if __name__ == "__main__":
#     stats = NumberStats()
#     stats.add_number(3)
#     stats.add_number(5)
#     stats.add_number(1)
#     stats.add_number(2)
#     print("Numbers added:", stats.count_numbers())
#     print("Sum of numbers:", stats.get_sum())
#     print("Mean of numbers:", stats.average())
