def check_prime(n):
    if n <= 1:
        print("Not prime")
        return

    isprime = True

    for i in range(2, n):
        if n % i == 0:
            isprime = False
            break

    if isprime:
        print("Prime")
    else:
        print("Not prime")


check_prime(int(input("Enter the Number : ")))