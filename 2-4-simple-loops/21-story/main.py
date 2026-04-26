sentence = ""
last_word = ""

while True:
    if last_word != "":
        if sentence == "":
            sentence += last_word
        else:
            sentence += f" {last_word}"

    word = input("Please type in a word: ")
    if word == "end" or word == last_word:
        break

    last_word = word

print(sentence)
