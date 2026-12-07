from typing import List, Set

def fibonacci(n: int) -> List[int]:
    if n <= 0:
        return []
    
    sequence: List[int] = []
    a, b = 0, 1
    
    while len(sequence) < n:
        sequence.append(a)
        a, b = b, a + b
        
    return sequence
print(fibonacci(5))