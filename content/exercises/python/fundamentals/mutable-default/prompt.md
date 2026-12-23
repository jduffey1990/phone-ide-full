Topic: why `def f(x, acc=[])` is a bug, and the None-sentinel fix

WHAT YOU ARE WRITING
--------------------
    add_item(item, basket=None) -> list

    Append `item` to `basket` and return the basket. If no basket is given,
    start a fresh empty one.

THE GOTCHA THIS DRILLS
----------------------
    The buggy version uses a mutable default:
        def add_item(item, basket=[]):   # BUG
            basket.append(item)
            return basket
    That default list is created ONCE at definition time and SHARED across
    every call that doesn't pass a basket - so calls leak into each other:
        add_item("a") -> ["a"]
        add_item("b") -> ["a", "b"]   # !! "a" is still there

    The fix: default to None, then create a new list inside the body:
        if basket is None:
            basket = []

REQUIREMENTS
------------
    - Each call WITHOUT a basket must start empty.
    - When a basket IS passed, append to that same list and return it.

EXAMPLE
-------
    add_item("a") == ["a"]
    add_item("b") == ["b"]            # NOT ["a", "b"]
    add_item("x", ["y"]) == ["y", "x"]
