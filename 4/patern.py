from typing import List

def right_aligned_triangle(height: int) -> List[str]:
    triangle: List[str] = []
    for row in range(1, height + 1):
        line_chars: List[str] = []
        # Inner loop 1: Add leading spaces
        for _ in range(height - row):
            line_chars.append(" ")
        # Inner loop 2: Add asterisks
        for _ in range(row):
            line_chars.append("*")
        triangle.append("".join(line_chars))
    return triangle

print("\n".join(right_aligned_triangle(4)))
