character = "-"
while True:
    txt = input("Please type in a string: ")
    if len(txt) == 0:
        break
    print(txt)
    print(character * len(txt))
