def length_of_longest(words: list[str]) -> int:
    longest_to_shortest = sorted(words, key=len, reverse=True)
    return len(longest_to_shortest[0])


if __name__ == "__main__":
    my_list = ["first", "second", "fourth", "eleventh"]

    result = length_of_longest(my_list)
    print(result)
    my_list = ["adele", "mark", "dorothy", "tim", "hedy", "richard"]

    result = length_of_longest(my_list)
    print(result)
