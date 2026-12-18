lst = [1,3,4,5,6]
try:
    a = int(input("Enter the number : "))
    b = int(input("Enter the number : "))
    print(a/b)
    print(lst[92])
    print(lst)
    
except ZeroDivisionError:
    print("Cannot divide by zeor")
except IndexError:
    print("Index error")
except ValueError:
    print("Enter the Correct Value")
else:
    print("No Exception Encountered")
finally:
    print("Exceuted During hte exception and not during the exception")


# create a menu driven calculater  6.for exit 1) additon ...value error , zeroDivision error