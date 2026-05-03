CHARACTER = "*"
WIDTH = 20
txt = input("Please type in a string: ")
padding = CHARACTER * (WIDTH - len(txt))
print(padding + txt)
