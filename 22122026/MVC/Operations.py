def askInput(choice):
    try:
       
        num_1 = int(input("Enter the 1st Number : "))
        num_2 = int(input("Enter the 2nd Number : "))
        
        if choice in (4, 5) and num_2 == 0:
            raise ArithmeticError("2nd Number cannot be Zero")
        

    except ArithmeticError as e:
        print("Error : ",e)
        return None

    except ValueError:
        print("Error : Please enter an valid input")
        return None
    
    else:
        return [num_1,num_2]

def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def multiply(a,b):
    return a*b
def division(a,b):
    return a/b
def modulus(a,b):
    return a%b