#a count of letters, digits, spaces and othersymbols
message = input("Enter the message : ")
letters = 0
digits = 0
space = 0
symbols = 0

for i in range(len(message)):
    if(message[i].isalpha()):
        letters +=1
    elif(message[i].isdigit()):
        digits +=1
    elif(message[i].isspace()):
        space +=1
    else:
        symbols +=1

print("Letters : ",letters)
print("Digits : ",digits)
print("Space : ",space)
print("Symbols : ",symbols)
    
    