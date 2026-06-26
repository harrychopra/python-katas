import re


def read_words(filename: str) -> list[str]:
    with open(filename, encoding="utf-8") as f:
        return f.read().strip().splitlines()


def find_words(search_term: str) -> list[str]:
    # change "*" regex quantifier to "any characters"
    pattern = re.compile(search_term.replace("*", ".*"))
    return [word for word in read_words("words.txt") if pattern.fullmatch(word)]


if __name__ == "__main__":
    print(find_words("*vokes"))
