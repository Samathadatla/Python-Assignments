from typing import List, Set, Tuple

def pair_sums(nums: List[int]) -> Set[Tuple[int, int]]:
    valid_pairs: Set[Tuple[int, int]] = set()
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            a, b = nums[i], nums[j]
            if a != b and (a + b) % 2 == 0:
                # Ensure ordered pair (smaller, larger) so a < b holds
                ordered_pair = (min(a, b), max(a, b))
                valid_pairs.add(ordered_pair)
    return valid_pairs


print(pair_sums([1, 2, 3, 4, 5]))