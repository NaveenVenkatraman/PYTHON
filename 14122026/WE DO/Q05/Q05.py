fee = {
    "python" : 2500,
    "c++" : 2000,
    "sql" : 1800
}

for key,value in fee.items():
    print(key," : ",value)
    
for key in fee.keys():
    print(key)
    
for value in fee.values():
    print(value)
    
print(fee.get("sql","not offered"))
print(fee.get("Java","not offered"))

fee.update({"python": 2700,"git":1200})

removed_fee = fee.pop("sql")
print("Removed SQL fee:", removed_fee)

del fee["c++"]

for key,value in fee.items():
    print(key," : ",value)
