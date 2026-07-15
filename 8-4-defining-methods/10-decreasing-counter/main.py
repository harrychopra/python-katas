class DecreasingCounter:
    def __init__(self, value: int) -> None:
        self.value = value
        self._original_value = value

    def print_value(self) -> None:
        print("value:", self.value)

    def decrease(self) -> None:
        if self.value > 0:
            self.value -= 1

    def set_to_zero(self) -> None:
        self.value = 0

    def reset_original_value(self) -> None:
        self.value = self._original_value


if __name__ == "__main__":
    counter = DecreasingCounter(55)
    counter.decrease()
    counter.decrease()
    counter.decrease()
    counter.decrease()
    counter.print_value()
    counter.set_to_zero()
    counter.print_value()
    counter.decrease()
    counter.print_value()
    counter.reset_original_value()
    counter.print_value()
