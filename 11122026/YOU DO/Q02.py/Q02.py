numbers = tuple(map(int,input("Enter the numbers : ").split()))
print(numbers)
search = int(input("Search = "))
count = 0
for num in numbers:
    if(num == search):
        count += 1
print(search,f" appears: {count} time")