from dataclasses import dataclass


@dataclass
class Recipe:
    name: str
    prep_time: int
    ingredients: list[str]

    def with_time(self) -> str:
        return f"{self.name}, preparation time {self.prep_time} min"


def parse_recipe(block: str) -> Recipe:
    name, prep_time, *ingredients = block.splitlines()
    return Recipe(name, int(prep_time), ingredients)


def read_recipes(filename: str) -> list[Recipe]:
    with open(filename) as f:
        blocks = f.read().strip().split("\n\n")
        return [parse_recipe(block) for block in blocks]


def search_by_name(filename: str, word: str) -> list[str]:
    term = word.lower()
    return [r.name for r in read_recipes(filename) if term in r.name.lower()]


def search_by_time(filename: str, prep_time: int) -> list[str]:
    return [r.with_time() for r in read_recipes(filename) if r.prep_time <= prep_time]


def search_by_ingredient(filename: str, ingredient: str) -> list[str]:
    term = ingredient.lower()
    return [
        r.with_time()
        for r in read_recipes(filename)
        if any(term in ingredient.lower() for ingredient in r.ingredients)
    ]


if __name__ == "__main__":
    for recipe in search_by_name("recipes1.txt", "cake"):
        print(recipe)
    print("-----------")
    for recipe in search_by_time("recipes1.txt", 20):
        print(recipe)
    print("-----------")
    for recipe in search_by_ingredient("recipes1.txt", "eggs"):
        print(recipe)
