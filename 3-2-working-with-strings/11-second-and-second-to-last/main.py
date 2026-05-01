word = input("Please type in a string: ")
msg = "The second and the second to last characters are "
msg += word[1] if word[1] == word[len(word) - 2] else "different"
print(msg)
