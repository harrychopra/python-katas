txt = input("Please type in a string: ")

# idx = len(txt) - 1
# while idx >= 0:
#     print(txt[idx])
#     idx -= 1

for letter in txt[::-1]:
    print(letter)
