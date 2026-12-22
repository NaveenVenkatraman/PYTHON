try:
    with open(r"C:\Users\91936\Documents\PYTHON_ITOKYO_EXERCISES\21122026\YOU DO\Q02\employees.txt","a+") as content:
        content.write("\nVijay")
        content.seek(0)
        print(content.read())
except FileNotFoundError:
    print("File not found 404")