class ListProcessor:
    def __init__(self, items=None):
        # Avoid mutable default arguments; copy input list to avoid unintended side effects
        self.items = list(items) if items is not None else []

    def add_item(self, value):
        """Appends value to the end of the internal list."""
        self.items.append(value)

    def insert_item(self, position, value):
        """Inserts value at the specified index position."""
        self.items.insert(position, value)

    def remove_item(self, value):
        """Removes the first occurrence of value; does nothing if not present."""
        if value in self.items:
            self.items.remove(value)

    def pop_last(self):
        """Removes and returns the last element, or None if empty."""
        if not self.items:
            return None
        return self.items.pop()

    def find_max(self):
        """Returns the maximum value in the list, or None if empty."""
        if not self.items:
            return None
        return max(self.items)

    def unique_items(self):
        """Returns a new list of unique elements preserving first-appearance order."""
        seen = set()
        unique = []
        for item in self.items:
            if item not in seen:
                seen.add(item)
                unique.append(item)
        return unique

    def rotate_left(self, k):
        """Rotates the internal list left by k positions in place."""
        if not self.items:
            return
        k %= len(self.items)  # Handle k larger than list length or negative values
        # Slice assignment modifies the list in place
        self.items[:] = self.items[k:] + self.items[:k]

    @staticmethod
    def merge_sorted(list_a, list_b):
        """Merges two sorted lists into a new sorted list using two pointers."""
        merged = []
        i, j = 0, 0
        len_a, len_b = len(list_a), len(list_b)

        while i < len_a and j < len_b:
            if list_a[i] <= list_b[j]:
                merged.append(list_a[i])
                i += 1
            else:
                merged.append(list_b[j])
                j += 1

        # Append any remaining elements from either list
        merged.extend(list_a[i:])
        merged.extend(list_b[j:])
        return merged

    def flatten(self):
        """Flattens arbitrarily nested lists into a single flat list in place."""
        flat = []

        def _extract(sublist):
            for item in sublist:
                if isinstance(item, list):
                    _extract(item)
                else:
                    flat.append(item)

        _extract(self.items)
        self.items[:] = flat
processor = ListProcessor([10, 20, 20, 30])

processor.add_item(40)               # [10, 20, 20, 30, 40]
processor.insert_item(1, 15)         # [10, 15, 20, 20, 30, 40]
processor.remove_item(20)            # [10, 15, 20, 30, 40]
print(processor.pop_last())          # 40 -> list is now [10, 15, 20, 30]
print(processor.find_max())          # 30
print(processor.unique_items())      # [10, 15, 20, 30]

processor.rotate_left(2)             # [20, 30, 10, 15]
print(processor.items)

# Static method test
print(ListProcessor.merge_sorted([1, 4, 7], [2, 3, 8]))  # [1, 2, 3, 4, 7, 8]

# Flatten test
nested = ListProcessor([1, [2, [3, 4]], 5])
nested.flatten()
print(nested.items)                  # [1, 2, 3, 4, 5]
