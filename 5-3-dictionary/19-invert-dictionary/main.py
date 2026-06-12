from typing import Any


def invert(dictionary: dict[Any, Any]) -> None:
    pairs = list(dictionary.items())
    dictionary.clear()
    for k, v in pairs:
        dictionary[v] = k


if __name__ == "__main__":
    s = {1: "first", 2: "second", 3: "third", 4: "fourth"}
    invert(s)
    print(s)
