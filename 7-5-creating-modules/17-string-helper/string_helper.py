import re


def change_case(orig_string: str) -> str:
    return "".join(
        c.lower() if "A" <= c <= "Z" else c.upper() if "a" <= c <= "z" else c
        for c in orig_string
    )


def split_in_half(orig_string: str) -> tuple[str, str]:
    idx = len(orig_string) // 2
    return orig_string[:idx], orig_string[idx:]


def remove_special_characters(orig_string: str) -> str:
    return re.sub(r"[^a-zA-Z0-9 ]", "", orig_string)
