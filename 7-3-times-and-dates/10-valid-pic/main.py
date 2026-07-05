import re
from datetime import date

SHAPE = re.compile(r"[0-9]{6}[+\-A][0-9]{3}[0-9A-Z]")
CONTROL_CHARS = "0123456789ABCDEFHJKLMNPRSTUVWXY"
CENTURIES = {
    "+": 1800,
    "-": 1900,
    "A": 2000,
}


def is_it_valid(pic: str) -> bool:
    if not SHAPE.fullmatch(pic):
        return False

    dd, mm, yy = int(pic[:2]), int(pic[2:4]), int(pic[4:6])
    try:
        date(CENTURIES[pic[6]] + yy, mm, dd)
    except ValueError:
        return False

    number = int(pic[:6] + pic[7:10])
    return CONTROL_CHARS[number % 31] == pic[-1]


if __name__ == "__main__":
    print(is_it_valid("230827-906F"))
    print(is_it_valid("120488+246L"))
    print(is_it_valid("310823A9877"))
