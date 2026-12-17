numbers = [70, 90, 85]

first_largest = numbers[0]
second_largest = numbers[0]

for i in numbers:
    if i > first_largest:
        second_largest = first_largest
        first_largest = i

    elif i > second_largest and i != first_largest:
        second_largest = i

print("Largest Number:", first_largest)
print("Second Largest Number:", second_largest)