import csv
from datetime import timedelta

STARTED_FILE = "start_times.csv"
SUBMISSIONS_FILE = "submissions.csv"
TIME_LIMIT = timedelta(hours=3)


def to_time(time_str: str) -> timedelta:
    hh, mm = time_str.split(":")
    return timedelta(hours=int(hh), minutes=int(mm))


def read_start_times() -> dict[str, timedelta]:
    with open(STARTED_FILE, encoding="utf-8") as f:
        return {name: to_time(start) for name, start in csv.reader(f, delimiter=";")}


def read_submissions() -> list[tuple[str, int, int, timedelta]]:
    with open(SUBMISSIONS_FILE, encoding="utf-8") as f:
        return [
            (name, int(task), int(points), to_time(handed_in))
            for name, task, points, handed_in in csv.reader(f, delimiter=";")
        ]


def final_points() -> dict[str, int]:
    started = read_start_times()

    best: dict[tuple[str, int], int] = {}
    for name, task, points, handed_in in read_submissions():
        if handed_in - started[name] <= TIME_LIMIT:
            key = name, task
            best[key] = max(points, best.get(key, 0))

    totals: dict[str, int] = {}
    for (name, _), points in best.items():
        totals[name] = points + totals.get(name, 0)
    return totals


def cheaters() -> list[str]:
    started = read_start_times()
    late = {
        name
        for name, _, _, handed_in in read_submissions()
        if handed_in - started[name] > TIME_LIMIT
    }
    return [name for name in started if name in late]


if __name__ == "__main__":
    print(cheaters())
    print(final_points())
