choice = int(input("Enter the choice : "))
match choice:
    case 1:
         print("New ticket")
         
    case 2:
         print("Cancel ticket")
    case 3:
        print("View ticket")
    case _:
         print("Invalid choice")
    