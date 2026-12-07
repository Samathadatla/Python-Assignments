from typing import List, Set
def pattern_triangle(height: int) -> List[str]:
    if height <= 0:
        return []
        
    lines: List[str] = []
    
    for row in range(1, height + 1):
        spaces = " " * (height - row)
        stars = "*" * row
        lines.append(spaces + stars)
        
    return lines
