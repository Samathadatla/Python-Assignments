from typing import List, Set
def transpose(matrix: List[List[int]]) -> List[List[int]]:
    if not matrix or not matrix[0]:
        return []
        
    rows = len(matrix)
    cols = len(matrix[0])
    transposed: List[List[int]] = []
    
    for col_idx in range(cols):
        new_row: List[int] = []
        for row_idx in range(rows):
            new_row.append(matrix[row_idx][col_idx])
        transposed.append(new_row)
        
    return transposed
