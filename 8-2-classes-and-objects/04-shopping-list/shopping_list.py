class ShoppingList:
    def __init__(self) -> None:
        self.products: list[tuple[str, int]] = []

    def number_of_items(self) -> int:
        return len(self.products)

    def add(self, product: str, number: int) -> None:
        self.products.append((product, number))

    def item(self, n: int) -> str:
        return self.products[n - 1][0]

    def amount(self, n: int) -> int:
        return self.products[n - 1][1]


# -------------------------
# Write your solution here:
# -------------------------
def total_units(my_list: ShoppingList) -> int:
    return sum(count for _, count in my_list.products)


if __name__ == "__main__":
    my_list = ShoppingList()
    my_list.add("bananas", 10)
    my_list.add("apples", 5)
    my_list.add("pineapple", 1)

    print(total_units(my_list))
