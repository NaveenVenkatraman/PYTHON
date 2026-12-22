import DisplayMenu
import Operations
import DisplayResult

while True:
    
    choice = DisplayMenu.options()
    
    if choice > 0 and choice <6:
        if(choice == 6): break
        result = Operations.askInput(choice)
        if result is None: continue
        num_1,num_2 = result
            
        match choice:
            case 1:
                result = Operations.add(num_1,num_2)
            case 2:
                result = Operations.sub(num_1,num_2)
            case 3:
                result = Operations.multiply(num_1,num_2)
            case 4:
                result = Operations.division(num_1,num_2)
            case 5:
                result = Operations.modulus(num_1,num_2)
                
        DisplayResult.show(result)
    else:
        continue 