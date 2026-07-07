import json
import urllib.request

URL = "https://studies.cs.helsinki.fi/stats-mock/api/courses"


def retrieve_all() -> list[tuple[str, str, int, int]]:
    res = urllib.request.urlopen(URL)
    courses = json.loads(res.read())
    return [
        (c["fullName"], c["name"], c["year"], sum(c["exercises"]))
        for c in courses
        if c["enabled"]
    ]


def retrieve_course(course_name: str) -> dict[str, int]:
    course_url = f"{URL}/{course_name}/stats"
    res = urllib.request.urlopen(course_url)
    data = json.loads(res.read())

    stats: dict[str, int] = {
        "weeks": 0,
        "students": 0,
        "hours": 0,
        "exercises": 0,
    }

    for weekly in data.values():
        stats["weeks"] += 1
        stats["students"] = max(stats["students"], weekly.get("students", 0))
        stats["hours"] += weekly.get("hour_total", 0)
        stats["exercises"] += weekly.get("exercise_total", 0)

    stats["hours_average"] = (
        stats["hours"] // stats["students"]
        if stats["hours"] > 0 and stats["students"] > 0
        else 0
    )
    stats["exercises_average"] = (
        (stats["exercises"] // stats["students"])
        if stats["exercises"] > 0 and stats["students"] > 0
        else 0
    )

    return stats


if __name__ == "__main__":
    # courses = retrieve_all()
    # print(courses)
    course_stats = retrieve_course("docker2019")
    print(course_stats)
