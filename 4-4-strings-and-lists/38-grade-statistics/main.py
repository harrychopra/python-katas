def read_results() -> list[tuple[int, int]]:
    results = []
    while True:
        line = input("Exam points and exercises completed: ")
        if line == "":
            return results
        exam_points, exercises = line.split()
        results.append((int(exam_points), int(exercises)))


def grade(exam_points: int, total: int) -> int:
    if exam_points < 10 or total < 15:
        return 0
    elif total < 18:
        return 1
    elif total < 21:
        return 2
    elif total < 24:
        return 3
    elif total < 28:
        return 4
    else:
        return 5


def main() -> None:
    results = read_results()
    if not results:
        return

    totals = [(e + x // 10) for e, x in results]
    grades = [grade(e, t) for (e, _), t in zip(results, totals, strict=False)]

    counts = [grades.count(g) for g in range(6)]
    average = sum(totals) / len(totals)
    pass_pct = 100 * (len(grades) - counts[0]) / len(grades)

    print("Statistics:")
    print(f"Points average: {average:.1f}")
    print(f"Pass percentage: {pass_pct:.1f}")
    print("Grade distribution:")
    for i in range(len(counts) - 1, -1, -1):
        print(f"  {i}: {'*' * counts[i]}")


main()

#
# results = [
#     (15, 87),
#     (10, 55),
#     (11, 40),
#     (4, 17),
# ]
# results = [(18, 80), (15, 60)]
# results = [
#     (20, 100),
#     (10, 50),
#     (5, 10),
# ]
#
