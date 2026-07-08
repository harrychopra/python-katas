import csv
from datetime import timedelta

STARTED_FILE = "start_times.csv"
SUBMISSIONS_FILE = "submissions.csv"
ALLOWED_TIME = timedelta(hours=3)


def to_time(t: str) -> timedelta:
    hh, mm = t.split(":")
    return timedelta(hours=int(hh), minutes=int(mm))


def read_times(filename: str) -> list[tuple[str, timedelta]]:
    with open(filename, encoding="utf-8") as f:
        return [(line[0], to_time(line[-1])) for line in csv.reader(f, delimiter=";")]


def cheaters() -> list[str]:
    start_times = read_times(STARTED_FILE)
    started = dict(start_times)

    late = {
        name
        for name, handed_in in read_times(SUBMISSIONS_FILE)
        if handed_in - started[name] > ALLOWED_TIME
    }

    return [name for name, _ in start_times if name in late]


if __name__ == "__main__":
    print(cheaters())
