'''
Given the string "Hello World!", access and print:
The first character using positive indexing. The seventh character using positive indexing. 
The character obtained using the expression 2 + 4 as the index. 
The first character from the right using negative indexing. 
The last character from the right using
'''

str = "Hello World!"
print(str)
print("first character ",str[0])
print("seventh character ",str[7])
print("expression 2 + 4 as the index ",str[2+4])
print("first character from the right ",str[-1])
print("last character from the right ",str[-1*len(str)])


