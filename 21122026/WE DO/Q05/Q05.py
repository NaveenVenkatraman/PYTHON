try:
    student_records = open(r"C:\Users\91936\Documents\PYTHON_ITOKYO_EXERCISES\21122026\WE DO\Q05\students.txt","w")
    student_records.writelines("hello this is naveen\n i am from namakkal\n")
except FileNotFoundError:
    print("File not found 404")