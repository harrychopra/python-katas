STR_LENGTH = 3
txt = input("Please type in a word: ")
character = input("Please type in a character: ")

from_idx = txt.find(character)
if from_idx != -1 and from_idx + STR_LENGTH <= len(txt):
    to_idx = from_idx + STR_LENGTH
    print(txt[from_idx : to_idx])
