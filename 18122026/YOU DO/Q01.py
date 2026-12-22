try:
    locker_number = int(input("Enter the Locker Number : "))
    if(locker_number > 0):
        print("Locker : ",locker_number)
    else:
        raise ValueError("Invalid locker number for text that cannot be converted")
except ValueError as e:
    print(e)