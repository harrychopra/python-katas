def store_personal_data(person: tuple[str, int, float]) -> None:
    with open("people.csv", "a", encoding="utf-8") as f:
        name, age, height = person
        f.write(f"{name};{age};{height}\n")


if __name__ == "__main__":
    store_personal_data(("Sam Neeson", 42, 183))
