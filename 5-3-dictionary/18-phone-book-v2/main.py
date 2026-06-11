phone_book: dict[str, list[str]] = {}
while True:
    option = int(input("command (1 search, 2 add, 3 quit): "))
    if option == 3:
        print("quitting...")
        break
    name = input("name: ")
    if option == 1:
        numbers = phone_book.get(name)
        if numbers is not None:
            for number in phone_book[name]:
                print(number)
        else:
            print("no number")
    elif option == 2:
        number = input("number: ")
        phone_book.setdefault(name, []).append(number)
        print("ok!")
