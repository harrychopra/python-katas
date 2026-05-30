def everything_reversed(words: list[str]) -> list[str]:
    return [w[::-1] for w in words[::-1]]


if __name__ == "__main__":
    my_list = ["Hi", "there", "example", "one more"]
    new_list = everything_reversed(my_list)
    print(new_list)
