try:
    with open(r"C:\Users\91936\Documents\PYTHON_ITOKYO_EXERCISES\21122026\WE DO\Q08\students.txt","w+") as content:
        content.write("Arul\nKumar\nRavi")
        content.seek(0)
        print(content.read())
except FileNotFoundError:
    print("File not found 404")