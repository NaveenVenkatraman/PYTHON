import menu
import operations

while True:
    menu.display()
    choice = int(input(("Enter Your Choice : ")))
    
    if choice == 6 : break
    
    result = operations.ask_input(choice)
    if result is None: continue
    
    num_1,num_2 = result
    
    match choice:
        case 1:
            operations.addtion(num_1,num_2)
        case 2:
            operations.subtraction(num_1,num_2)
        case 3:
            operations.multiply(num_1,num_2)
        case 4:
            operations.division(num_1,num_2)
        case 5:
            operations.modulus(num_1,num_2)
        case _:
            print("Enter a Valid input")
            
        
