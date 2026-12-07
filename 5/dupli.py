from typing import List, Set
def find_duplicates(items: List[int]) -> Set[int]:
    counts: dict[int, int] = {}
    duplicates: Set[int] = set()
    
    for item in items:
        counts[item] = counts.get(item, 0) + 1
        if counts[item] > 1:
            duplicates.add(item)
            
    return duplicates
