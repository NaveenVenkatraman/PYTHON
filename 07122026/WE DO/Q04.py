start = int(input("Start : "))
end = int(input("End : "))
sum = 0


flag = True
for i in range(start,end+1):
    for j in range(2,i):
        
        if(i%j == 0):
            flag = False
            break
    if(flag):
        sum+=i
    flag = True
print(sum)