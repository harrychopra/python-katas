def all_the_longest(words: list[str]) -> list[str]:
    longest_len = max((len(w) for w in words), default=0)
    return [w for w in words if len(w) == longest_len]


if __name__ == "__main__":
    my_list = ["first", "second", "fourth", "eleventh"]

    result = all_the_longest(my_list)
    print(result)  # ['eleventh']
    my_list = ["adele", "mark", "dorothy", "tim", "hedy", "richard"]

    result = all_the_longest(my_list)
    print(result)  # ['dorothy', 'richard']
