def oldest_person(people: list[tuple[str, int]]) -> str:
    name, _ = min(people, key=lambda p: p[1])
    return name


if __name__ == "__main__":
    p1 = ("Adam", 1977)
    p2 = ("Ellen", 1985)
    p3 = ("Mary", 1953)
    p4 = ("Ernest", 1997)
    people = [p1, p2, p3, p4]

    print(oldest_person(people))


# name, _ = min(people, key=lambda p: p[1]) # interpreted
#
# from operator import itemgetter
# name, _ = min(people, key=itemgetter(1))  # runs in C
