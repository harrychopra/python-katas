txt = input("Please type in a string: ")
for from_idx in range(len(txt) - 1, -1, -1):
    print(txt[from_idx:])
