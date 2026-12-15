'''
Enter a string and count the number of vowels and consonants
present in it. Ignore spaces and special characters
'''

vowels = {'a','e','i','o','u'}
str = input("Enter the string : ").strip().lower()
v_count =0
c_count = 0

for i in range(len(str)):
    if(str[i] in vowels):
        v_count +=1
    elif(str[i].isalpha()):
        c_count += 1
        
print("Vowels Count : ",v_count)
print("Consonants Count : ",c_count)