def addition(a, b):
    print(f"\n  Result : {a + b}")
    print("-" * 35)


def subtraction(a, b):
    print(f"\n  Result : {a - b}")
    print("-" * 35)


def multiply(a, b):
    print(f"\n  Result : {a * b}")
    print("-" * 35)


def division(a, b):
    print(f"\n  Result : {a / b}")
    print("-" * 35)


def modulus(a, b):
    print(f"\n  Result : {a % b}")
    print("-" * 35)


def ask_input(choice):
    try:
        print("\n" + "-" * 35)
        num_1 = int(input("  Enter First Number  : "))
        num_2 = int(input("  Enter Second Number : "))
        print("-" * 35)

        if choice in (4, 5) and num_2 == 0:
            raise ZeroDivisionError("Division by zero is not allowed")

    except ValueError:
        print("\n  Error: Invalid input!")
        print("-" * 35)
        return None

    except ZeroDivisionError as e:
        print(f"\n  Error: {e}")
        print("-" * 35)
        return None

    else:
        return [num_1, num_2]