from dataclasses import dataclass
from typing import override


@dataclass
class LunchCard:
    balance: float

    def deposit_money(self, amount: float) -> None:
        if amount < 0:
            raise ValueError("You cannot deposit an amount of money less than zero")
        self.balance += amount

    def eat_lunch(self) -> None:
        if self.balance >= 2.6:
            self.balance -= 2.6

    def eat_special(self) -> None:
        if self.balance >= 4.6:
            self.balance -= 4.6

    @override
    def __str__(self) -> str:
        return f"The balance is {self.balance:.1f} euros"


def main() -> None:
    peters_card = LunchCard(20)
    graces_card = LunchCard(30)
    peters_card.eat_special()
    graces_card.eat_lunch()
    print("Peter:", peters_card)
    print("Grace:", graces_card)
    peters_card.deposit_money(20)
    graces_card.eat_special()
    print("Peter:", peters_card)
    print("Grace:", graces_card)
    peters_card.eat_lunch()
    peters_card.eat_lunch()
    graces_card.deposit_money(50)
    print("Peter:", peters_card)
    print("Grace:", graces_card)


main()
