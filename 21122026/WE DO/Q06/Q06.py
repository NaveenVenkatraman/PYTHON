try:
    student_record = open(r"C:\Users\91936\Documents\PYTHON_ITOKYO_EXERCISES\21122026\WE DO\Q06\students.txt","a")
    student_record.write("\nSuresh")
except FileNotFoundError:
    print("File not found 404")
finally:
    student_record.close()
    