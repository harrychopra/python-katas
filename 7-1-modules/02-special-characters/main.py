from string import ascii_letters, punctuation

LETTERS = frozenset(ascii_letters)
PUNCTUATION = frozenset(punctuation)


def separate_characters(my_string: str) -> tuple[str, str, str]:
    letters: list[str] = []
    punctuation: list[str] = []
    other: list[str] = []

    for char in my_string:
        if char in LETTERS:
            letters.append(char)
        elif char in PUNCTUATION:
            punctuation.append(char)
        else:
            other.append(char)
    return "".join(letters), "".join(punctuation), "".join(other)


if __name__ == "__main__":
    parts = separate_characters("Olé!!! Hey, are ümläüts wörking?")
    print(parts[0])
    print(parts[1])
    print(parts[2])
