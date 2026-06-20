def read_words() -> list[str]:
    with open("wordlist.txt") as f:
        return [line.strip() for line in f]


def main() -> None:
    words = read_words()
    text = input("Write text: ")
    checked = [w if w.lower() in words else f"*{w}*" for w in text.split(" ")]
    print(" ".join(checked))


main()
