import DisplayMenu
import Operations

while True:
    
    choice = DisplayMenu.options()
    
    if(choice == 6): break
    
    result = Operations.askInput(choice)
    if result is None: continue
    num_1,num_2 = result
    
    match choice:
        case 1:
            Operations.add(num_1,num_2)
        case 2:
            Operations.sub(num_1,num_2)
        case 3:
            Operations.multiply(num_1,num_2)
        case 4:
            Operations.division(num_1,num_2)
        case 5:
            Operations.modulus(num_1,num_2)