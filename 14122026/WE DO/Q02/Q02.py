'''
Sets and Dictionaries
Edit the Equipment Register
Problem Statement:
Start with equipment_codes containing MIC01, CAM02 and 
TRP03. Use a for loop to display each code. Add LGT04 with 
add(). Add CAB05 and BAT06 together with update(), passing a 
set literal. Remove CAM02 using remove() and attempt to 
remove MIX07 using discard(). Traverse the final set to display 
the remaining codes in any order.
'''

equipment_codes = {"MIC01", "CAM02","TRP03"}
for i in equipment_codes:
    print(i,end=" ")
equipment_codes.add("LGT04")
equipment_codes.update({"CAB05","BAT06"})
equipment_codes.remove("CAM02")
equipment_codes.discard("MIX07")
print("\n")
for i in equipment_codes:
    print(i,end=" ")