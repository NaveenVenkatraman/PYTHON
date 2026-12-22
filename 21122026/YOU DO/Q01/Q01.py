try:
    with open(r"C:\Users\91936\Documents\PYTHON_ITOKYO_EXERCISES\21122026\YOU DO\Q01\books.txt","r") as content:
        print(content.read())
except FileNotFoundError:
    print("File not found 404")