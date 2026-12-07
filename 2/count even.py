def count_evens(n, m):
    """count of even numbers in the inclusive range [n, m]."""
    count=0
    current=n
    
    while current<=m:
        if current % 2==0:
            count += 1
        current += 1
        
    print(f"Even numbers between {n} and {m}: {count}")

count_evens(1, 10)
count_evens(10, 100)
count_evens(15, 30)

