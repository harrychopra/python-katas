txt = input("Please type in a string: ")
string = input("Please type in a substring: ")

idx1 = txt.find(string)
idx2 = -1

if idx1 != -1:
    idx2 = txt.find(string, idx1 + len(string))

if idx2 != -1:
    print(f"The second occurrence of the substring is at index {idx2}.")
else:
    print("The substring does not occur twice in the string.")
