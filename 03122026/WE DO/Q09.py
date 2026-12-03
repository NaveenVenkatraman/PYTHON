name1 = input()
mark1 = float(input())

name2 = input()
mark2 = float(input())

print("{:<20}{:>8}".format("Name", "Mark"))
print("-" * 28)

print("{:<20}{:>8.2f}".format(name1, mark1))
print("{:<20}{:>8.2f}".format(name2, mark2))
print("-" * 28)