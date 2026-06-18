def read_students(filename: str) -> dict[int, str]:
    students: dict[int, str] = {}
    with open(filename) as f:
        for line in f:
            student_id, first_name, last_name = line.strip().split(";")
            if student_id == "id":
                continue
            students[int(student_id)] = f"{first_name} {last_name}"
    return students


def read_exercises(filename: str) -> dict[int, int]:
    exercises: dict[int, int] = {}
    with open(filename) as f:
        for line in f:
            student_id, *counts = line.strip().split(";")
            if student_id == "id":
                continue
            exercises[int(student_id)] = sum(int(count) for count in counts)
    return exercises


def main() -> None:
    if True:
        student_info = input("Student information: ")
        exercise_data = input("Exercises completed: ")
    else:
        student_info = "students1.csv"
        exercise_data = "exercises1.csv"

    students = read_students(student_info)
    exercises = read_exercises(exercise_data)

    for student_id, name in students.items():
        print(name, exercises[student_id])


main()
