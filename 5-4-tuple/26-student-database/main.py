# Type alias
Students = dict[str, dict[str, int]]


def add_student(students: Students, name: str) -> None:
    students.setdefault(name, {})


def grade_average(courses: dict[str, int]) -> float:
    return sum(courses.values()) / len(courses) if courses else 0.0


def print_student(students: Students, name: str) -> None:
    if name in students:
        print(f"{name}:")
        courses = students[name]
        if courses:
            print(f" {len(courses)} completed courses:")
            for course_name, grade in courses.items():
                print(f"  {course_name} {grade}")
            print(f" average grade {grade_average(courses):.1f}")
        else:
            print(" no completed courses")
    else:
        print(f"{name}: no such person in the database")


def add_course(students: Students, name: str, course: tuple[str, int]) -> None:
    course_name, grade = course
    if name in students and grade != 0:
        course_list = students[name]
        if course_name in course_list:
            grade = max(grade, course_list[course_name])
        course_list[course_name] = grade


def summary(students: Students) -> None:
    if not students:
        return

    most = max(students, key=lambda name: len(students[name]))
    best = max(students, key=lambda name: grade_average(students[name]))

    print(f"students {len(students)}")
    print(f"most courses completed {len(students[most])} {most}")
    print(f"best average grade {grade_average(students[best]):.1f} {best}")
