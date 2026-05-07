txt = input("Please type in a sentence: ")

# Approach 1
# idx = 0
# while idx < len(txt):
#     if txt[idx] != " " and (idx == 0 or txt[idx - 1] == " "):
#         print(txt[idx])
#     idx += 1

# Approach 2
for word in txt.split(" "):
    print(word[0])
