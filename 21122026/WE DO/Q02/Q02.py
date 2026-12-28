try:
    student_records = open(r"C:\Users\91936\Documents\PYTHON_ITOKYO_EXERCISES\21122026\WE DO\Q01\students.txt", "r")
    for i in range(0,3):
        print(student_records.readline())
    

except FileNotFoundError:
    print("File not found")

finally:
    print("File read completed.")
    student_records.close()
    