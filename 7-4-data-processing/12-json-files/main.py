import json


def print_persons(filename: str) -> None:
    with open(filename, encoding="utf-8") as f:
        people = json.loads(f.read())
    for person in people:
        hobbies = ", ".join(person["hobbies"])
        print(f"{person['name']} {person['age']} years ({hobbies})")


if __name__ == "__main__":
    print_persons("file1.json")
