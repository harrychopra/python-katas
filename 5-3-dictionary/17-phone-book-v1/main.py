phone_book: dict[str, str] = {}
while True:
    option = int(input("command (1 search, 2 add, 3 quit): "))
    if option == 3:
        print("quitting...")
        break
    name = input("name: ")
    if option == 1:
        print(phone_book.get(name, "no number"))
    elif option == 2:
        number = input("number: ")
        phone_book[name] = number
        print("ok!")
