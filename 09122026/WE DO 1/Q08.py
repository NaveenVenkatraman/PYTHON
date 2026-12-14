age = int(input("Enter the age : "))
flag = int(input("Enter the flag : "))

if(not flag):
    print("Badge Requierd")
elif(age > 18):
    print("Access Granted")
else:
    print("Age requirement not met")