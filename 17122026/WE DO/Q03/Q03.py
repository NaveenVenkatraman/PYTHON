def check_prime(n):
    if n <= 1:
        return "Not prime"
       
    isprime = True

    for i in range(2, n):
        if n % i == 0:
            isprime = False
            break

    if isprime:
        return "Prime Number"
    else:
        return "Not prime Number"


print(check_prime(int(input("Enter the Number : "))))