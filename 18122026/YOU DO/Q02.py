try: 
    labels = ["A1","A2","A3"]
    print(labels)
    index = int(input("Enter the seat index : "))
    if(index < 0):
        raise IndexError("Seat index out of range")
    print("Seat : ",labels[index])
        
except ValueError:
    print("Enter a valid input")
except IndexError as e:
    print(e)
