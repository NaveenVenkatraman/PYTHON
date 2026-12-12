names = ("John", "Mary", "David", "Anu")
sea = "Mary"
tuple = ()
for i in range(4):
    tuple = tuple + (input(f"{i+1}. "),)
print(tuple)
print()
search = input("Enter the search : ")
if(search in tuple):
    print(search," is present in the tuple")
else:
    print(search," is not present  in the tuple")