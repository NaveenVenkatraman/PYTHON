number = input("Enter the Roll Number : ")
result = ""

for i in range(len(number),5):
    result += "0"

print(result+number)

