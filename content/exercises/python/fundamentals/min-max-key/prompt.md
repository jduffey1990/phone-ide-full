Topic: pick an extreme by a computed field; survive empty input

WHAT YOU ARE WRITING
--------------------
    cheapest(tours) -> str | None

    `tours` is a list of dicts, each {"name": str, "price": number}.
    Return the NAME of the lowest-priced tour. On a tie, the FIRST such tour
    wins (that's min's natural behavior). If `tours` is empty, return None.

THE PYTHONIC MOVE + GOTCHA
--------------------------
    min(iterable, key=fn) returns the ELEMENT minimizing fn - here the whole
    dict, from which you pull "name":
        winner = min(tours, key=lambda t: t["price"], default=None)
        return winner["name"] if winner is not None else None

    GOTCHA: plain min([]) raises ValueError. The `default=` argument is the
    clean guard for empty input - no try/except, no len() check.

REQUIREMENTS
------------
    - Return the name string, or None when empty.
    - Ties -> first tour at that price.

EXAMPLE
-------
    cheapest([{"name": "a", "price": 5}, {"name": "b", "price": 3}]) == "b"
    cheapest([]) is None
