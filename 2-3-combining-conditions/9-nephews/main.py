name = input("Please type in your name: ")
uncle = ""

if name == "Huey" or name == "Dewey" or name == "Louie":
    uncle = "Donald Duck"
elif name == "Morty" or name == "Ferdie":
    uncle = "Mickey Mouse"

if uncle != "":
    print(f"I think you might be one of {uncle}'s nephews.")
else:
    print("You're not a nephew of any character I know of.")
