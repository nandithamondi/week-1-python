def check_even_odd(n):
    if n%2 == 0:
        return "Even"
    else:
        return "Odd"

def check_prime(n):
    if n <= 1:
        return "Not prime"

    for i in range (2, n):
        if n%i==0:
            return "Not prime"

    return "Prime"

num = int(input("Enter a number: "))
print("The number is: ", check_even_odd(num))
print("Prime check: ", check_prime(num))
