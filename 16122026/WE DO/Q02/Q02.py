'''Given a list, perform the following slicing operations:
Access elements from index 2 up to index 6.
Access elements from the beginning up to index 5.
Access elements from index 3 to the end.
Access elements using negative indexes.
Display the list in reverse order.
'''
numbers = [5, 2, 8, 1, 3,9,9]
print("elements from index 2 up to index 6 ",numbers[2:6])
print("elements from the beginning up to index 5 ",numbers[:5])
print("elements from index 3 to the end ",numbers[3:])
print("Display the list in reverse order.")
for i in range(len(numbers)-1,0,-1):
    print(numbers[i],end=" ")

