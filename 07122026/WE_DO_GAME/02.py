
actual_width = 134
actual_height = 25

adjusted_width = 132p
adjusted_height = 23

split = int(adjusted_width * 0.70)

for i in range(adjusted_height):
    for j in range(adjusted_width):
        if i == 0 or i == adjusted_height - 1:
            print("—", end="")
        elif j == 0 or j == split or j == adjusted_width - 1:
            print("│", end="")
        else:
            print(" ", end="")
    print()
