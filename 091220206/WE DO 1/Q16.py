operator = input("Enter the operator : ")
if(operator == "+" or operator == "-" or operator =="*" or operator == "/" or operator == "%" ):
    num_1 = int(input("Enter the number 1 "))
    num_2 = int(input("Enter the number 2 ")) 
    match operator:
        case "+":
            print("Sum :",num_1 + num_1)
        case "-":
            print("Difference ",num_1-num_2)
        case "/":
            if(num_2 == 0):
                print("Cannot divide by zero")
            else:
                print("Divide : ",num_1/num_2)
        case "*":
            print("Multiply : ",num_1*num_2)
        case "%":
            if(num_2 == 0):
                print("Cannot divide by zero")
            else:
                print("Divide : ",num_1%num_2)
        case _ : 
            print("Opps error.!")
else:
    print("Invalid Error")