def same_chars(txt: str, i1: int, i2: int) -> bool:
    return False if i1 >= len(txt) or i2 >= len(txt) else txt[i1] == txt[i2]


if __name__ == "__main__":
    print(same_chars("programmer", 6, 7))  # True
    print(same_chars("programmer", 0, 4))  # False
    print(same_chars("programmer", 0, 12))  # False
