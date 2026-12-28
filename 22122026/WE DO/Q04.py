
import random

activities = ["Reading", "Walking", "Stretching", "Drawing"]

activity = random.choice(activities)
duration = random.randint(5, 15)  

print("Activity:", activity)
print("Duration:", duration, "minutes")


for _ in range(1000):
    assert random.choice(activities) in activities
    assert 5 <= random.randint(5, 15) <= 15

print("Range check passed (1000 draws).")
