st = ((101, "Aman", 98), (102, "Geet", 95), (103, "Sahil", 87), (104, "Pawan", 79))

print("First Recor : ",st[0])
print("Name in First Record: ",st[0][1])
print("Marks in Last Record: ",st[-1][-1])

print("S_No \tRoll_No\t Name \tMark")
for i in range(len(st)):
    print(i+1,end="\t")
    for j in range(len(st[0])):
         print(st[i][j],end="\t")
    print()