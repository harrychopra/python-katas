# Shopping list

Assuming we have a `ShoppingList` object referenced in a variable named `shopping_list`, the object can be handled with the following methods:

```py
print(shopping_list.number_of_items())
print(shopping_list.item(1))
print(shopping_list.amount(1))
print(shopping_list.item(2))
print(shopping_list.amount(2))
```

Sample output

```txt
2
Bananas
4
Milk
1

```

Please write a function named `total_units(my_list: ShoppingList)`, which takes a `ShoppingList` type object as its argument. The function should calculate the total number of units listed, and return the value.

You can use the following code to test your function:

```py
if __name__ == "__main__":
    my_list = ShoppingList()
    my_list.add("bananas", 10)
    my_list.add("apples", 5)
    my_list.add("pineapple", 1)

    print(total_units(my_list))
```

Sample output

```txt
16

```
