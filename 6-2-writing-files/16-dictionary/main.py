FILENAME = "dictionary.txt"


def read_words(filename: str) -> list[tuple[str, str]]:
    try:
        with open(filename, encoding="utf-8") as f:
            rows = (line.strip().split(";", 1) for line in f)
            return [(finnish, english) for finnish, english in rows]
    except FileNotFoundError:
        return []


def add_entry(filename: str, fn: str, en: str) -> None:
    with open(filename, "a", encoding="utf-8") as f:
        f.write(f"{fn};{en}\n")


def search(filename: str, term: str) -> list[tuple[str, str]]:
    return [
        (finnish, english)
        for finnish, english in read_words(filename)
        if term in finnish or term in english
    ]


def main() -> None:
    while True:
        print("1 - Add word, 2 - Search, 3 - Quit")
        choice = int(input("Function: "))
        if choice == 3:
            print("Bye!")
            return

        if choice == 1:
            finnish = input("The word in Finnish: ")
            english = input("The word in English: ")
            add_entry(FILENAME, finnish, english)
            print("Dictionary entry added")
        elif choice == 2:
            search_term = input("Search term: ")
            for finnish, english in search(FILENAME, search_term):
                print(f"{finnish} - {english}")


main()
