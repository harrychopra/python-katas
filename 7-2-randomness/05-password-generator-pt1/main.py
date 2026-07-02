from random import choices
from string import ascii_lowercase


def generate_password(length: int) -> str:
    return "".join(choices(ascii_lowercase, k=length))


if __name__ == "__main__":
    for _ in range(10):
        print(generate_password(8))
