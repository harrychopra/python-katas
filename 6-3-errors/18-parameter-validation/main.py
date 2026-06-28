def new_person(name: str, age: int) -> tuple[str, int]:
    problems: list[str] = []

    if len(name.split(" ")) < 2:
        problems.append("name must contain at least two words")
    if len(name) > 40:
        problems.append("name must not be longer than 40 characters")
    if not 0 <= age <= 150:
        problems.append("age must be between 0 and 150")

    if problems:
        raise ValueError(",".join(problems))
    return name, age
