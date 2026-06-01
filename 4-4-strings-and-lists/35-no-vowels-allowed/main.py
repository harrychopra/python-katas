def no_vowels(txt: str) -> str:
    VOWELS = "aeiou"
    return "".join(c for c in txt if c not in VOWELS)


if __name__ == "__main__":
    my_string = "this is an example"
    print(no_vowels(my_string))
