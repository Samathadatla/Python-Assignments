from typing import List

def multiplication_table(n: int) -> List[List[int]]:
    table: List[List[int]] = []
    for i in range(n):
        row: List[int] = []
        for j in range(n):
            row.append((i + 1) * (j + 1))
        table.append(row)
    return table

print(multiplication_table(3))
print(multiplication_table(1))
print(multiplication_table(2))