import csv
from datetime import timedelta

STARTED_FILE = "start_times.csv"
SUBMISSIONS_FILE = "submissions.csv"
TIME_LIMIT = timedelta(hours=3)


def to_time(time_str: str) -> timedelta:
    hh, mm = time_str.split(":")
    return timedelta(hours=int(hh), minutes=int(mm))


def read_times(filename: str) -> list[tuple[str, timedelta]]:
    with open(filename, encoding="utf-8") as f:
        return [(row[0], to_time(row[-1])) for row in csv.reader(f, delimiter=";")]


def cheaters() -> list[str]:
    start_times = read_times(STARTED_FILE)
    started = dict(start_times)

    late = {
        name
        for name, handed_in in read_times(SUBMISSIONS_FILE)
        if handed_in - started[name] > TIME_LIMIT
    }
    return [name for name, _ in start_times if name in late]


def final_points() -> dict[str, int]:
    start_times = read_times(STARTED_FILE)
    started = dict(start_times)

    all_points: dict[str, list[int]] = {}
    with open(SUBMISSIONS_FILE, encoding="utf-8") as f:
        for row in csv.reader(f, delimiter=";"):
            name, task, points, handed_in = row
            if to_time(handed_in) - started[name] > TIME_LIMIT:
                continue
            all_points.setdefault(name, [0 for _ in range(8)])
            all_points[name][int(task) - 1] = max(
                int(points), all_points[name][int(task) - 1]
            )
    return {name: sum(points) for name, points in all_points.items()}


if __name__ == "__main__":
    print(cheaters())
    print(final_points())
