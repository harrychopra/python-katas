def read_students(filename: str) -> dict[int, str]:
    students: dict[int, str] = {}
    with open(filename) as f:
        for line in f:
            student_id, first_name, last_name = line.strip().split(";")
            if student_id == "id":
                continue
            students[int(student_id)] = f"{first_name} {last_name}"
    return students


def read_totals(filename: str) -> dict[int, int]:
    points: dict[int, int] = {}
    with open(filename) as f:
        for line in f:
            student_id, *counts = line.strip().split(";")
            if student_id == "id":
                continue
            points[int(student_id)] = sum(int(count) for count in counts)
    return points


def get_grade(exam_point: int, exercises: int) -> int:
    EXERCISES_PER_POINT = 4
    GRADE_LIMITS = [15, 18, 21, 24, 28]

    total_points = exam_point + exercises // EXERCISES_PER_POINT
    return sum(total_points >= limit for limit in GRADE_LIMITS)


def get_grades(
    exam_points: dict[int, int], exercises: dict[int, int]
) -> dict[int, int]:
    return {
        student_id: get_grade(ep, exercises[student_id])
        for student_id, ep in exam_points.items()
    }


def main() -> None:
    if True:
        students = read_students(input("Student information: "))
        exercises = read_totals(input("Exercises completed: "))
        exam_points = read_totals(input("Exam points: "))
    else:
        students = read_students("students1.csv")
        exercises = read_totals("exercises1.csv")
        exam_points = read_totals("exam_points1.csv")

    grades = get_grades(exam_points, exercises)

    for student_id, name in students.items():
        print(name, grades[student_id])


main()
