def histogram(string: str) -> None:
    counts: dict[str, int] = {}
    for c in string:
        counts[c] = counts.get(c, 0) + 1

    for c, n in counts.items():
        print(c, "*" * n)


if __name__ == "__main__":
    histogram("abba")
    print()
    histogram("statistically")
