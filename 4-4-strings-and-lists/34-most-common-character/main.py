def most_common_character(txt: str) -> str:
    # best_char = txt[0]
    # best_count = txt.count(txt[0])

    # for c in txt:
    #     count = txt.count(c)
    #     if count > best_count:
    #         best_char = c
    #         best_count = count

    # return best_char
    #
    return max(txt, key=txt.count)


if __name__ == "__main__":
    first_string = "abcdbde"
    print(most_common_character(first_string))

    second_string = "exemplaryelementary"
    print(most_common_character(second_string))

    third_string = "aabbbbcccc"
    print(most_common_character(third_string))
