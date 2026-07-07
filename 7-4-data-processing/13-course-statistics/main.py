import json
import urllib.request

URL = "https://studies.cs.helsinki.fi/stats-mock/api/courses"


def retrieve_all() -> list[tuple[str, str, int, int]]:
    res = urllib.request.urlopen(URL)
    courses = json.load(res)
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
        "weeks": len(data),
        "students": max((course["students"] for course in data.values()), default=0),
        "hours": sum(course["hour_total"] for course in data.values()),
        "exercises": sum(course["exercise_total"] for course in data.values()),
    }

    stats["hours_average"] = (
        stats["hours"] // stats["students"] if stats["students"] else 0
    )
    stats["exercises_average"] = (
        (stats["exercises"] // stats["students"]) if stats["students"] else 0
    )
    return stats


if __name__ == "__main__":
    # courses = retrieve_all()
    # print(courses)
    course_stats = retrieve_course("docker2019")
    print(course_stats)
