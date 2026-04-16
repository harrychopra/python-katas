from math import sqrt

valueA = int(input("Value of a: "))
valueB = int(input("Value of b: "))
valueC = int(input("Value of c: "))

pos_root = ((valueB * -1) + sqrt(valueB**2 - 4 * valueA * valueC)) / (2 * valueA)
neg_root = ((valueB * -1) - sqrt(valueB**2 - 4 * valueA * valueC)) / (2 * valueA)

print(f"The roots are {pos_root} and {neg_root}")
