
import math

readings = [4, 9, 16]

count = len(readings)
total = sum(readings)
largest = max(readings)

print("Count:", count)
print("Total:", total)
print("Average:", round(total / count, 2))
print("Square root of largest:", math.sqrt(largest))


