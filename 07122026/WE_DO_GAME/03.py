
actual_width = 133
actual_height = 25

adjusted_width = 131
adjusted_height = 23

split_1 = int(adjusted_width * 0.70)
split_2 = int(adjusted_width * 0.90)

print("Divider 1 ",split_1)
print("Divider 2 ",split_2)

for i in range(adjusted_height):
    for j in range(adjusted_width):
        if i == 0 or i == adjusted_height - 1:
            print("—", end="")
        elif j == 0 or j == split_1 or j == adjusted_width - 1 or j == split_2:
            print("│", end="")
        else:
            print(" ", end="")
    print()
