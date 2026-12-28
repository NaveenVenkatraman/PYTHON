
import math as m

items = int(input("Enter item count: "))
capacity = int(input("Enter carton capacity: "))

if items < 0 or capacity <= 0:
    print("Item count cannot be negative and capacity must be positive.")
else:
    print("Cartons needed:", m.ceil(items / capacity))


