def sum_of_primes(limit: int) -> int:
    total = 0
    
    for num in range(2, limit):
        # Skip even numbers greater than 2 immediately
        if num > 2 and num % 2 == 0:
            continue
            
        is_prime = True
        for divisor in range(3, int(num ** 0.5) + 1, 2):
            if num % divisor == 0:
                is_prime = False
                break
                
        if not is_prime:
            continue
            
        total += num
        
    return total
print(sum_of_primes(5)) #2+3=5