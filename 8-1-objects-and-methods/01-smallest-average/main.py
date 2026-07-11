type Person = dict[str, str | int]


def average(p: Person) -> float:
    return sum(int(p[f"result{n}"]) for n in range(1, 4)) / 3


def smallest_average(person1: Person, person2: Person, person3: Person) -> Person:
    return min((person1, person2, person3), key=average)


if __name__ == "__main__":
    person1 = {"name": "Mary", "result1": 2, "result2": 3, "result3": 3}
    person2 = {"name": "Gary", "result1": 5, "result2": 1, "result3": 8}
    person3 = {"name": "Larry", "result1": 3, "result2": 1, "result3": 1}
    print(smallest_average(person1, person2, person3))
