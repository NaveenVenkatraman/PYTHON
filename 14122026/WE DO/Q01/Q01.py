'''Sets and Dictionaries
Unique Workshop Badges
Problem Statement:
A trainer recorded badge IDs 101, 103, 101, 105 and 103. 
Create badge_ids directly with a set literal using curly braces 
and include the duplicate entries in the literal. Use len() to 
report the number of unique badges. Check whether badge 105 
is registered using in. Do not use a list or set().'''


badge_ids = {101, 103, 101, 105 ,103}
print("Unique badges : ",len(badge_ids))
print("105 is registered : ",105 in badge_ids)
