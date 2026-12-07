def print_odds(n):
    """Prints all odd numbers from 1 up to n (inclusive)."""
    print(f"Odd numbers from 1 to {n}:")
    for i in range(1,n+1,2):#1 skip2 3 skip4 5...n
        print(i,end=" ")
    print()


print_odds(9)
print_odds(21)
print_odds(50)