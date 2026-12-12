tuple =(10, 20, 30, 40, 50,10)
target = 10
occurance = 0
for i in range(len(tuple)):
    if(tuple[i] == target):
        occurance += 1
print(target," Occurs ",occurance," times")
