

robotics = {"K1", "K2", "K3", "K5"}
electronics = {"K2", "K4", "K5", "K6"}

print("Union:", robotics | electronics)


print("Intersection:", robotics & electronics)


print("Robotics only:", robotics - electronics)


print("Electronics only:", electronics - robotics)

symmetric = robotics ^ electronics
print("Symmetric difference:", symmetric)

print("Equality check:", symmetric == (robotics - electronics) | (electronics - robotics))
