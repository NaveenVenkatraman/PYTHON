try:
    student_records = open(r"C:\Users\91936\Documents\PYTHON_ITOKYO_EXERCISES\21122026\WE DO\Q01\students.txt", "r")
    content = student_records.readlines()
    print(content)
except FileNotFoundError:
    print("File not found 404")
finally:
    student_records.close()