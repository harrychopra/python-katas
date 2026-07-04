from datetime import datetime

MILLENNIUM_EVE = datetime(1999, 12, 31)


def main() -> None:
    day = int(input("Day: "))
    month = int(input("Month: "))
    year = int(input("Year: "))

    birthday = datetime(year, month, day)
    time_diff = MILLENNIUM_EVE - birthday

    if birthday <= MILLENNIUM_EVE:
        print(f"You were {time_diff.days} days old on the eve of the new millennium.")
    else:
        print("You weren't born yet on the eve of the new millennium.")


main()
