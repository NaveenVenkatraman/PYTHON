
total = 0
count = 0
while(True):
    num = int(input("Enter the number : "))
    if(num == 0):
        break
    
    if(num >= 0):
            count+=1
            total += num
 
print("count : ",count)
print("Sum : ",total)
