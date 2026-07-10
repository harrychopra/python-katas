import difflib

WORDLIST_FILE = "wordlist.txt"


def read_words() -> list[str]:
    with open(WORDLIST_FILE, encoding="utf-8") as f:
        return f.read().splitlines()


def unrecognised_words(wordlist: list[str], text: str) -> list[str]:
    words = [word.strip() for word in text.lower().split(" ")]
    return [w for w in set(words) if w not in wordlist]


def main() -> None:
    wordlist = read_words()
    text = input("write text: ")

    misspelled = unrecognised_words(wordlist, text)
    if not misspelled:
        return

    print(
        " ".join(
            f"*{w}*" if w.strip().lower() in misspelled else w for w in text.split(" ")
        )
    )
    print("suggestions:")
    for word in misspelled:
        print(f"{word}: {', '.join(difflib.get_close_matches(word, wordlist))}")


main()
