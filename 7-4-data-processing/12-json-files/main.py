import json


def print_persons(filename: str) -> None:
    with open(filename, encoding="utf-8") as f:
        people = json.loads(f.read())
    for p in people:
        print(f"{p['name']} {p['age']} years ({', '.join(p['hobbies'])})")


if __name__ == "__main__":
    print_persons("file1.json")
