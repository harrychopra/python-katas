def dict_of_numbers() -> dict[int, str]:
    ref = {
        0: "zero",
        1: "one",
        2: "two",
        3: "three",
        4: "four",
        5: "five",
        6: "six",
        7: "seven",
        8: "eight",
        9: "nine",
        10: "ten",
        11: "eleven",
        12: "twelve",
        13: "thirteen",
        15: "fifteen",
        18: "eighteen",
        20: "twenty",
        30: "thirty",
        40: "forty",
        50: "fifty",
        80: "eighty",
    }
    result: dict[int, str] = {}
    for n in range(100):
        if n in ref:
            result[n] = ref[n]
        elif n < 20:
            result[n] = ref[n - 10] + "teen"
        elif n % 10 == 0:
            result[n] = ref[n // 10] + "ty"
        else:
            ones = n % 10
            tens = n // 10 * 10
            result[n] = result[tens] + "-" + ref[ones]
    return result


if __name__ == "__main__":
    numbers = dict_of_numbers()
    print(numbers[2])
    print(numbers[11])
    print(numbers[45])
    print(numbers[99])
    print(numbers[0])
