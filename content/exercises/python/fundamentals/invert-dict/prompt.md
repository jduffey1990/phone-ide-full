Topic: flip key->value into value->[keys], handling repeated values

WHAT YOU ARE WRITING
--------------------
    invert(d) -> dict

    `d` maps key -> value, and DIFFERENT keys may share the same value:
        {"a": 1, "b": 2, "c": 1}
    Return the inverse mapping value -> sorted list of the keys that had it:
        {1: ["a", "c"], 2: ["b"]}

    You can't just swap to {value: key} because that loses every key after
    the first collision - so the values become LISTS.

THE PYTHONIC MOVE
-----------------
    Group as you go with setdefault (or a defaultdict(list)):
        out.setdefault(value, []).append(key)
    then sort each list at the end (or sort the keys first so lists come out
    ordered).

REQUIREMENTS
------------
    - Each value maps to a list of keys, sorted ascending.
    - Empty dict -> {}.

EXAMPLE
-------
    invert({"a": 1, "b": 2, "c": 1}) == {1: ["a", "c"], 2: ["b"]}
