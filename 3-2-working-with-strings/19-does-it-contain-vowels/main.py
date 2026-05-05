VOWELS = "aeo"
txt = input("Please type in a string: ")
for vowel in VOWELS:
    print(f"{vowel} {'found' if vowel in txt else 'not found'}")
