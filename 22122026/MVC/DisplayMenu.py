def options():
    print("-"*28)
    print("\tCALCULATOR")
    print("-"*28)
    print("1. Additon\t+")
    print("2. Subtraction\t-")
    print("3. Multiplication\tx")
    print("4. Division\t/")
    print("5. Modulus\t%")
    print("6. Exit\t")
    print("-"*28)
    try:
        choice = int(input("Enter Your Choice : "))
    except ValueError:
        print("Invalid choice")
        choice = 6
    else:
        return choice
    
        
   