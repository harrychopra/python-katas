WIDTH = 30
CHARACTER = "*"

txt = input("Word: ")
pad_width = (WIDTH - len(txt) - 2) // 2
l_padding = " " * pad_width
r_padding = " " * (pad_width + len(txt) % 2)

print(CHARACTER * WIDTH)
print(CHARACTER + l_padding + txt + r_padding + CHARACTER)
print(CHARACTER * WIDTH)
