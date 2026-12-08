number = int(input("Enter the Number : "))
sum = 0
while(number > 0):
    digit = number%10
    sum+=digit
    print(digit)
    number //= 10
print("sum = ",sum)
    