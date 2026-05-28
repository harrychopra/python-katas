def shortest(words: list[str]) -> str:
    shortest_to_longest = sorted(words, key=len)
    return shortest_to_longest[0]


if __name__ == "__main__":
    my_list = ["first", "second", "fourth", "eleventh"]

    result = shortest(my_list)
    print(result)
    my_list = ["adele", "mark", "dorothy", "tim", "hedy", "richard"]

    result = shortest(my_list)
    print(result)
