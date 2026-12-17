'''Separate Even and Odd Numbers
Problem Statement:
Given a list of numbers, create two separate lists: one containing even numbers and another containing odd numbers.
'''

odd = []
even = []
numbers = [1,2,3,6,4,7,5,33,5,66,4]
for i in numbers:
    if(i%2==0):
        even.append(i)
    else:
        odd.append(i)
print("Even List : ",even)
print("Odd List : ",odd)