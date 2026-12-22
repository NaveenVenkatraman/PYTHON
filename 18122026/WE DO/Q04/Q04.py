entries = input("Enter the entries: ").split(",")

valid_order = 0

for item in entries:
    try:
        quantity = int(item.strip())

        if quantity < 1 or quantity > 10:
            raise ArithmeticError("Invalid range")

        print(item.strip(), ": Valid Order")
        valid_order += 1

    except ValueError:
        print(item.strip(), ": Invalid Input")

    except ArithmeticError:
        print(item.strip(), ": Invalid Range")

print("Valid Orders:", valid_order)