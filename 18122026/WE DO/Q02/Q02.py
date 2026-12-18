lst = [1,3,4,5,6]
try:
    a = int(input("Enter the number : "))
    b = int(input("Enter the number : "))
    print(a/b)
    
except ZeroDivisionError:
    print("Cannot divide by zeor")

except ValueError:
    print("Enter the Correct Value")
