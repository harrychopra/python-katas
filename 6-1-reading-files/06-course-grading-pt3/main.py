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
    totals: dict[int, int] = {}
    with open(filename) as f:
        for line in f:
            student_id, *counts = line.strip().split(";")
            if student_id == "id":
                continue
            totals[int(student_id)] = sum(int(count) for count in counts)
    return totals


def calculate_grade(total_point: int) -> int:
    GRADE_LIMITS = [15, 18, 21, 24, 28]
    return sum(total_point >= limit for limit in GRADE_LIMITS)


def get_grades(total_points: dict[int, int]) -> dict[int, int]:
    return {
        student_id: calculate_grade(points)
        for student_id, points in total_points.items()
    }


def get_totals(
    exam_points: dict[int, int], exercises: dict[int, int]
) -> dict[int, int]:
    EXERCISES_PER_POINT = 4
    return {
        student_id: exam_point + exercises[student_id] // EXERCISES_PER_POINT
        for student_id, exam_point in exam_points.items()
    }


def main() -> None:
    if False:
        students = read_students(input("Student information: "))
        exercises = read_totals(input("Exercises completed: "))
        exam_points = read_totals(input("Exam points: "))
    else:
        students = read_students("students1.csv")
        exercises = read_totals("exercises1.csv")
        exam_points = read_totals("exam_points1.csv")

    totals = get_totals(exam_points, exercises)
    grades = get_grades(totals)

    print(
        f"{'name':30}{'exec_nbr':10}{'exec_pts.':10}{'exm_pts.':10}{'tot_pts.':10}{'grade':10}"
    )
    for student_id, name in students.items():
        tot_pts = totals[student_id]
        exec_nbr = exercises[student_id]
        exm_pts = exam_points[student_id]
        exec_pts = tot_pts - exm_pts
        grade = grades[student_id]
        print(
            f"{name:30}{exec_nbr:<10}{exec_pts:<10}{exm_pts:<10}{tot_pts:<10}{grade:<10}"
        )


main()
