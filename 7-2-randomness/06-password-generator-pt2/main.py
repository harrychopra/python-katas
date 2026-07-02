import random
import string


def generate_strong_password(
    length: int, has_numbers: bool, has_special_chars: bool
) -> str:
    SPECIAL_CHARS = list("!?=+-()#")
    NUMBERS = [str(i) for i in range(10)]

    required = [random.choice(string.ascii_lowercase)]
    pool = list(string.ascii_lowercase)

    if has_numbers:
        required.append(random.choice(NUMBERS))
        pool += NUMBERS
    if has_special_chars:
        required.append(random.choice(SPECIAL_CHARS))
        pool += SPECIAL_CHARS

    password = required + random.choices(pool, k=(length - len(required)))
    return "".join(password)


if __name__ == "__main__":
    for _ in range(10):
        print(generate_strong_password(8, True, True))
