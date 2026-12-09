from typing import Iterable, Iterator, List, TypeVar, Generic, Optional

T = TypeVar("T")


class SmartSet(Generic[T]):
    """A custom wrapper around Python's built-in set with extended utility methods."""

    def __init__(self, iterable: Optional[Iterable[T]] = None) -> None:
        self._items: set[T] = set(iterable) if iterable is not None else set()

    def add(self, item: T) -> None:
        """Add a single element to the set."""
        self._items.add(item)

    def remove(self, item: T) -> None:
        """Remove an element; raise a KeyError if the element is absent."""
        self._items.remove(item)

    def contains(self, item: T) -> bool:
        """Return True if the element exists in the set."""
        return item in self._items

    def size(self) -> int:
        """Return the number of elements."""
        return len(self._items)

    def to_list(self) -> List[T]:
        """Return a sorted list of the set's elements."""
        return sorted(self._items)  # type: ignore

    def _validate_others(self, others: tuple["SmartSet[T]", ...]) -> List[set[T]]:
        """Helper to ensure all passed arguments are SmartSet instances."""
        extracted = []
        for other in others:
            if not isinstance(other, SmartSet):
                raise TypeError(f"Expected SmartSet instance, got {type(other).__name__}")
            extracted.append(other._items)
        return extracted

    def union(self, *others: "SmartSet[T]") -> "SmartSet[T]":
        """Return a new SmartSet representing the union with any number of other SmartSet instances."""
        other_sets = self._validate_others(others)
        return SmartSet(self._items.union(*other_sets))

    def intersection(self, *others: "SmartSet[T]") -> "SmartSet[T]":
        """Return a new SmartSet representing the intersection with any number of other SmartSet instances."""
        other_sets = self._validate_others(others)
        return SmartSet(self._items.intersection(*other_sets))

    def difference(self, *others: "SmartSet[T]") -> "SmartSet[T]":
        """Return a new SmartSet representing the difference from the current set with other SmartSet instances."""
        other_sets = self._validate_others(others)
        return SmartSet(self._items.difference(*other_sets))

    def symmetric_difference(self, other: "SmartSet[T]") -> "SmartSet[T]":
        """Return a new SmartSet representing the symmetric difference with a single SmartSet."""
        if not isinstance(other, SmartSet):
            raise TypeError(f"Expected SmartSet instance, got {type(other).__name__}")
        return SmartSet(self._items.symmetric_difference(other._items))

    @classmethod
    def from_list(cls, lst: List[T]) -> "SmartSet[T]":
        """Create a SmartSet from a plain list, discarding duplicates automatically."""
        return cls(lst)

    def __len__(self) -> int:
        return len(self._items)

    def __contains__(self, item: object) -> bool:
        return item in self._items

    def __iter__(self) -> Iterator[T]:
        return iter(self._items)

    def __repr__(self) -> str:
        return f"SmartSet({list(self._items)})"

    def __eq__(self, other: object) -> bool:
        if isinstance(other, SmartSet):
            return self._items == other._items
        return NotImplemented
    
