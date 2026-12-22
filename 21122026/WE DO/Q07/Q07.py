try:
    with open(r"C:\Users\91936\Documents\PYTHON_ITOKYO_EXERCISES\21122026\WE DO\Q07\students.txt","r") as content:
        print(content.read())
except FileNotFoundError:
    print("File not found 404")