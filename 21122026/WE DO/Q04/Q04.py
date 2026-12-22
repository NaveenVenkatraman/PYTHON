try:
    with open(r"C:\Users\91936\Documents\PYTHON_ITOKYO_EXERCISES\21122026\WE DO\Q04\students.txt","w") as content:
        content.write("Naveen\n")
        content.write("Namakkal\n")
        content.write("Tamil Nadu\n")
        content.write("India\n")
except FileNotFoundError:
    print("File not found 404")