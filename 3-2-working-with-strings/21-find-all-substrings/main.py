STR_LENGTH = 3
txt = input("Please type in a word: ")
character = input("Please type in a character: ")
from_idx = -1
while True:
    from_idx = txt.find(character, from_idx + 1)
    if from_idx == -1 or from_idx + STR_LENGTH > len(txt):
        break
    to_idx = from_idx + STR_LENGTH
    print(txt[from_idx : to_idx])
