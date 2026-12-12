numbers = tuple(map(int,input("Enter the numbers : ").split()))
print(numbers)

sum = 0
count = 0
for num in numbers:
    count += 1
    sum += num
    
print("Number of elements : ",count)
print(f"Average {sum}/{count} : ",sum/count)