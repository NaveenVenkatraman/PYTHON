morning_group_reserved = {101, 102, 103,106}
afternoon_group_reserved = {103, 104, 105,106}

print(morning_group_reserved | afternoon_group_reserved ==  morning_group_reserved.union(afternoon_group_reserved))
print(morning_group_reserved & afternoon_group_reserved == morning_group_reserved.intersection(afternoon_group_reserved))
print(morning_group_reserved - afternoon_group_reserved == morning_group_reserved.difference(afternoon_group_reserved))
print(morning_group_reserved ^ afternoon_group_reserved == morning_group_reserved.difference_update(afternoon_group_reserved))


