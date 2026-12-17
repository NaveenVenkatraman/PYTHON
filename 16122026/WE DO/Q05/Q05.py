first  = ["Asha", "Bala", "Asha"]
second = ["Bala", "Chitra"]


print("F : ",first)
print("S : ",second)

firstOnly = []
secondOnly = []

for name in first:
    if name not in second:
        if(name not in firstOnly):
            firstOnly.append(name)

for name in second:
    if name not in first:
        if(name not in secondOnly):
            secondOnly.append(name)
        
print(firstOnly)
print(secondOnly)
