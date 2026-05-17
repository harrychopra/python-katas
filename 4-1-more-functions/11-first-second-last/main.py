def get_word(txt: str, nth: int) -> str:
    word_breaks = 0
    from_idx = 0
    idx = 0
    while idx < len(txt):
        if txt[idx] == " ":
            word_breaks += 1
            if word_breaks == nth:
                break
            from_idx = idx + 1
        idx += 1
    return txt[from_idx:idx]


def first_word(sentence: str) -> str:
    return get_word(sentence, 1)


def second_word(sentence: str) -> str:
    return get_word(sentence, 2)


def last_word(sentence: str) -> str:
    return get_word(sentence, 0)


if __name__ == "__main__":
    sentence = "it was a dark and stormy python"
    print(first_word(sentence))  # it
    print(second_word(sentence))  # was
    print(last_word(sentence))  # python
