for row in range(1,4):
    for col in range(1,4):
        if(row == col):
            print(" ✘ ", end=" ")
        else:
            print(" ✔ ", end=" ")
    print("\n")