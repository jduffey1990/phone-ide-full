Topic: dict.fromkeys vs set() (set loses order)

WHAT YOU ARE WRITING
--------------------
    dedupe(seq) -> list

    Return the items of `seq` with duplicates removed, keeping the FIRST
    occurrence of each and the original order otherwise.

THE GOTCHA + THE MOVE
---------------------
    list(set(seq)) removes duplicates but SCRAMBLES order - sets are
    unordered. The clean order-preserving trick uses the fact that dicts keep
    insertion order:
        list(dict.fromkeys(seq))
    fromkeys builds a dict with each item as a key (later dups are ignored),
    and dict keys remember the order they were first inserted.

REQUIREMENTS
------------
    - First occurrence wins; order preserved.
    - Items are hashable (ints, strings, tuples).
    - Empty input -> [].

EXAMPLE
-------
    dedupe([3, 1, 3, 2, 1]) == [3, 1, 2]
    dedupe(["a", "a", "b"]) == ["a", "b"]
