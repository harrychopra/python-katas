import random

FILENAME = "words.txt"


def words(n: int, beginning: str) -> list[str]:
    with open(FILENAME, encoding="utf-8") as f:
        matches = {line for line in f.read().splitlines() if line.startswith(beginning)}

    if len(matches) < n:
        raise ValueError(f"asked for {len(matches)} words, found only {len(matches)}")
    return random.sample(sorted(matches), k=n)


if __name__ == "__main__":
    word_list = words(3, "bob")
    for word in word_list:
        print(word)
