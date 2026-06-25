def read_students(filename: str) -> dict[int, str]:
    students: dict[int, str] = {}
    with open(filename, encoding="utf-8") as f:
        next(f)
        for line in f:
            sid, first, last = line.strip().split(";")
            students[int(sid)] = f"{first} {last}"
    return students


def read_scores(filename: str) -> dict[int, int]:
    result: dict[int, int] = {}
    with open(filename, encoding="utf-8") as f:
        next(f)
        for line in f:
            sid, *points = map(int, line.strip().split(";"))
            result[sid] = sum(points)
    return result


def read_info(filename: str) -> tuple[str, int]:
    with open(filename, encoding="utf-8") as f:
        course, credits = (line.split(":")[1].strip() for line in f.read().splitlines())
        return course, int(credits)


def exercise_points(exec_nbr: int) -> int:
    return exec_nbr // 4


def total_points(exam_pts: int, exec_nbr: int) -> int:
    return exam_pts + exercise_points(exec_nbr)


def calculate_grade(tot_pts: int) -> int:
    grade_limits = [15, 18, 21, 24, 28]
    return sum(tot_pts >= limit for limit in grade_limits)


def main() -> None:
    students = read_students(input("Student information: "))
    exercises = read_scores(input("Exercises completed: "))
    exam_points = read_scores(input("Exam points: "))
    course_name, credit = read_info(input("Course information: "))

    with (
        open("results.txt", "w", encoding="utf-8") as stats,
        open("results.csv", "w", encoding="utf-8") as grades,
    ):
        row_tmpl = "{:<30}{:<10}{:<10}{:<10}{:<10}{:<10}"
        heading = f"{course_name}, {credit} credits"
        stats.write(heading + "\n")
        stats.write("=" * len(heading) + "\n")
        stats.write(
            row_tmpl.format(
                "name", "exec_nbr", "exec_pts.", "exm_pts.", "tot_pts.", "grade"
            )
            + "\n"
        )
        for sid, name in students.items():
            exec_nbr = exercises[sid]
            exec_pts = exercise_points(exec_nbr)
            tot_pts = total_points(exam_points[sid], exec_nbr)
            grade = calculate_grade(tot_pts)

            stats.write(
                row_tmpl.format(
                    name, exec_nbr, exec_pts, exam_points[sid], tot_pts, grade
                )
                + "\n"
            )

            grades.write(f"{sid};{name};{grade}\n")
    print("Results written to files results.txt and results.csv")


main()
