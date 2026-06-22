FILENAME = "diary.txt"


def read_entries() -> list[str]:
    try:
        with open(FILENAME, encoding="utf-8") as f:
            return f.read().strip().splitlines()
    except FileNotFoundError:
        return []


def add_entry(entry: str) -> None:
    with open(FILENAME, "a", encoding="utf-8") as f:
        f.write(entry + "\n")


def main() -> None:
    while True:
        print("1 - add an entry, 2 - read entries, 0 - quit")
        fn = int(input("Function: "))
        if fn == 0:
            print("Bye now!")
            return

        if fn == 1:
            entry = input("Diary entry: ")
            add_entry(entry)
            print("Diary saved\n")
        elif fn == 2:
            print("Entries:")
            for entry in read_entries():
                print(entry)


main()
