from dataclasses import dataclass

ROW = "{:<30}{:<10}{:<10}{:<10}{:<10}{:<10}"
GRADE_LIMITS = [15, 18, 21, 24, 28]
EXERCISES_PER_POINT = 4


@dataclass
class Result:
    student_id: int
    name: str
    exec_nbr: int
    exec_pts: int
    exm_pts: int
    tot_pts: int
    grade: int


def read_students(filename: str) -> dict[int, str]:
    students: dict[int, str] = {}
    with open(filename, encoding="utf-8") as f:
        next(f)
        for line in f:
            sid, first, last = line.strip().split(";")
            students[int(sid)] = f"{first} {last}"
    return students


def read_totals(filename: str) -> dict[int, int]:
    result: dict[int, int] = {}
    with open(filename, encoding="utf-8") as f:
        next(f)
        for line in f:
            sid, *points = map(int, line.strip().split(";"))
            result[sid] = sum(points)
    return result


def read_course_info(filename: str) -> tuple[str, int]:
    course_info: dict[str, str] = {}
    with open(filename, encoding="utf-8") as f:
        for line in f:
            key, value = [txt.strip() for txt in line.split(":", 1)]
            course_info[key] = value
    return course_info["name"], int(course_info["study credits"])


def build_results(
    students: dict[int, str], exam_points: dict[int, int], exercises: dict[int, int]
) -> list[Result]:
    results: list[Result] = []
    for student_id, name in students.items():
        exec_nbr = exercises.get(student_id, 0)
        exec_pts = exec_nbr // EXERCISES_PER_POINT
        exm_pts = exam_points[student_id]
        tot_pts = exec_pts + exm_pts
        grade = sum(tot_pts >= limit for limit in GRADE_LIMITS)
        results.append(
            Result(student_id, name, exec_nbr, exec_pts, exm_pts, tot_pts, grade)
        )
    return results


def write_report(
    filename: str, course_info: tuple[str, int], results: list[Result]
) -> None:
    course_name, study_credit = course_info
    with open(filename, "w", encoding="utf-8") as report:
        title = f"{course_name}, {study_credit} credits"
        header = ROW.format(
            "name", "exec_nbr", "exec_pts.", "exm_pts.", "tot_pts.", "grade"
        )
        report.write(f"{title}\n{'=' * len(title)}\n{header}\n")
        report.writelines(
            ROW.format(r.name, r.exec_nbr, r.exec_pts, r.exm_pts, r.tot_pts, r.grade)
            + "\n"
            for r in results
        )


def write_grades(filename: str, results: list[Result]) -> None:
    with open(filename, "w", encoding="utf-8") as grades:
        grades.writelines(f"{r.student_id};{r.name};{r.grade}\n" for r in results)


def main() -> None:
    students = read_students(input("Student information: "))
    exercises = read_totals(input("Exercises completed: "))
    exam_points = read_totals(input("Exam points: "))
    course_info = read_course_info(input("Course information: "))

    results = build_results(students, exam_points, exercises)
    write_report("results.txt", course_info, results)
    write_grades("results.csv", results)
    print("Results written to files results.txt and results.csv")


main()
