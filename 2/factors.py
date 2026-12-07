def print_factors(n):
    """Prints all positive factors of integer n"""
    print(f"Factors of {n}:")
    for i in range(1,n+1):#includes n
        if n%i==0:
            print(i)
print_factors(9)
print_factors(20)
print_factors(100)