
from math import pi, sqrt

area = float(input("Enter circle area: "))

if area <= 0:
    print("Area must be positive.")
else:
    radius = sqrt(area / pi)
    print(f"Radius: {radius:.2f}")


