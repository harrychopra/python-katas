import csv
from datetime import datetime, timedelta

START_TIMES_FILE = "start_times.csv"
SUBMISSION_TIMES_FILE = "submissions.csv"
ALLOWED_TIME = timedelta(hours=3)


def to_time(t: str) -> datetime:
    hh, mm = t.split(":")
    return datetime(1970, 1, 1, int(hh), int(mm))


def read_times(filename: str) -> list[tuple[str, datetime]]:
    with open(filename, encoding="utf-8") as f:
        return [(line[0], to_time(line[-1])) for line in csv.reader(f, delimiter=";")]


def has_cheated(
    s_name: str,
    start_time: datetime,
    sub_times: list[tuple[str, datetime]],
) -> bool:
    _, sub_time = max(
        ((name, sub_time) for name, sub_time in sub_times if s_name == name),
        key=lambda pair: pair[1],
    )
    return sub_time - start_time > ALLOWED_TIME


def cheaters() -> list[str]:
    start_times = read_times(START_TIMES_FILE)
    submission_times = read_times(SUBMISSION_TIMES_FILE)

    return [
        name
        for name, start_time in start_times
        if has_cheated(name, start_time, submission_times)
    ]


if __name__ == "__main__":
    print(cheaters())
