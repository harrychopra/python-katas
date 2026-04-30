txt1 = input("Please type in a string 1: ")
txt2 = input("Please type in a string 2: ")

if len(txt1) > len(txt2):
    print(f"{txt1} is longer")
elif len(txt2) > len(txt1):
    print(f"{txt2} is longer")
else:
    print("The strings are equally long")
