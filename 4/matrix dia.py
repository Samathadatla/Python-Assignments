from typing import List

def diagonal_difference(matrix: List[List[int]]) -> int:
    n = len(matrix)
    primary_sum = 0
    secondary_sum = 0

    for i in range(n):
        for j in range(n):
            # Primary diagonal condition
            if i == j:
                primary_sum += matrix[i][j]
            # Secondary diagonal condition
            if i + j == n - 1:
                secondary_sum += matrix[i][j]

    return abs(primary_sum - secondary_sum)

mat = [[11, 2, 4], [4, 5, 6], [10, 8, -12]]
print(diagonal_difference(mat)) 
