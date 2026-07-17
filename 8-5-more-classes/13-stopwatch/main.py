from dataclasses import dataclass
from typing import override


@dataclass
class Stopwatch:
    seconds: int = 0
    minutes: int = 0

    def tick(self) -> None:
        self.seconds = (self.seconds + 1) % 60
        if self.seconds == 0:
            self.minutes = (self.minutes + 1) % 60

    @override
    def __str__(self) -> str:
        return f"{self.minutes:02}:{self.seconds:02}"


if __name__ == "__main__":
    watch = Stopwatch()
    for _ in range(3600):
        print(watch)
        watch.tick()
