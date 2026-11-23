from typing import Any, TypeVar, Generic, Self

T = TypeVar('T', str, int, 'Collection[int]', 'Collection[str]')


class Collection(Generic[T]):
    """Generic collection class with basic collection operations."""

    def __init__(self, *args, asSet=False):
        self._items = set() if asSet else list()
        for arg in args:
            self.add(arg)

    def add(self, item: T) -> Self:
        item = frozenset(item) if isinstance(item, (set, dict)) else item

        if isinstance(self._items, list):
            self._items.append(item)
        else:
            self._items.add(item if not isinstance(item, list) else tuple(item))

        return self

    def contains(self, item: Any) -> bool:
        if isinstance(item, list) and isinstance(self._items, set):
            item = tuple(item)
        return item in self._items

    def size(self) -> int:
        return len(self._items)

    @classmethod
    def zip(cls, l1, l2) -> Self:
        return cls(*list(zip(l1, l2)))

    def __contains__(self, item: Any) -> bool:
        return self.contains(item)

    def __len__(self) -> int:
        return len(self._items)

    def __iter__(self):
        return iter(self._items)

    def __repr__(self):
        elements = []
        for item in self._items:
            if isinstance(item, set | frozenset):
                elements.append(f"{{{', '.join(repr(e) for e in item)}}}")
            else:
                elements.append(repr(item))

        r = ', '.join(elements)
        return f"[{r}]" if isinstance(self._items, list) else f"{{{r}}}"#
        

    def pset(self) -> list[set[T]]:
        """Return the power set using backtracking."""
        return list(self.pset_gen())

    def pset_gen(self):
        """Yield each subset using backtracking."""
        items = list(dict.fromkeys(self._items))
        subset = []

        def backtrack(index):
            if index == len(items):
                yield set(subset)
                return

            yield from backtrack(index + 1)

            subset.append(items[index])
            yield from backtrack(index + 1)
            subset.pop()

        yield from backtrack(0)

    def perm(self) -> list[list[T]]:
        """Return all permutations of this Collection."""
        return list(self.perm_gen())

    def perm_gen(self):
        """Yield permutations using backtracking."""
        items = list(self._items)
        used = [False] * len(items)
        current = []

        def backtrack():
            if len(current) == len(items):
                yield current.copy()
                return

            for i in range(len(items)):
                if not used[i]:
                    used[i] = True
                    current.append(items[i])

                    yield from backtrack()

                    current.pop()
                    used[i] = False

        yield from backtrack()
    # Power-set and permutation methods will be implemented in later tasks.