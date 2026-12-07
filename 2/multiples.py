def count_divisibles(n, m):
    """Prints counts of integers divisible by 2 and by 3 in [n, m]."""
    div_by_2=0
    div_by_3=0
    
    for num in range(n,m+1):
        if num % 2==0:
            div_by_2 +=1
        if num % 3==0:
            div_by_3 +=1
            
    print(f"In range [{n}, {m}]:")
    print(f"- Divisible by 2: {div_by_2}")
    print(f"- Divisible by 3: {div_by_3}")


count_divisibles(1, 10)

