from dataclasses import dataclass
from typing import override


@dataclass
class Clock:
    hours: int = 0
    minutes: int = 0
    seconds: int = 0

    def tick(self) -> None:
        self.seconds = (self.seconds + 1) % 60
        if self.seconds == 0:
            self.minutes = (self.minutes + 1) % 60
            if self.minutes == 0:
                self.hours = (self.hours + 1) % 24

    def set(self, hours: int, minutes: int) -> None:
        self.hours = hours
        self.minutes = minutes
        self.seconds = 0

    @override
    def __str__(self) -> str:
        return f"{self.hours:02}:{self.minutes:02}:{self.seconds:02}"


if __name__ == "__main__":
    clock = Clock(23, 59, 55)
    print(clock)
    clock.tick()
    print(clock)
    clock.tick()
    print(clock)
    clock.tick()
    print(clock)
    clock.tick()
    print(clock)
    clock.tick()
    print(clock)
    clock.tick()
    print(clock)

    clock.set(12, 5)
    print(clock)
